# Self-hosting

This guide takes you from nothing to a working copy of Ministry Mapper on your own server: backend, backups, frontend, and the checks that prove it works. Read the [Deployment Guide](deployment.md) first to see what each part needs. [Backend Setup](backend-setup.md) and [Frontend Setup](frontend-setup.md) hold the full reference for every setting.

!!! warning "Consider the hosted service first"
    Self-hosting means you run the servers, the backups and the updates, and you are responsible for your users' data. If that is more than you want, use [ministry-mapper.com](https://ministry-mapper.com).

## What you will set up

![What you will set up: a static host for the front end, a reverse proxy and backend container, and Litestream backing up to a bucket](assets/diagrams/self-hosting-light.svg#only-light)
![What you will set up: a static host for the front end, a reverse proxy and backend container, and Litestream backing up to a bucket](assets/diagrams/self-hosting-dark.svg#only-dark)

The example below uses one Linux server (amd64) with Docker, Docker Compose and nginx. Any platform that meets the [backend](deployment.md#what-the-backend-needs) and [frontend](deployment.md#what-the-frontend-needs) needs works the same way.

## 1. Before you start

Have these ready:

- Two hostnames with DNS pointing at your server, for example `app.example.com` (frontend) and `api.example.com` (backend)
- An S3-compatible bucket and an access key for it (for backups)
- SMTP credentials (for sign-in mail)
- A MailerSend API key and a verified sender address (for digests and reports)
- A [Geoapify](https://www.geoapify.com) API key (for maps)
- A Google OAuth client (the Google button always shows; see [Backend Setup](backend-setup.md#google))
- Optional: Sentry DSNs, a LaunchDarkly project, an OpenAI key, an Umami site

## 2. Backend

### Configure

```bash
sudo mkdir -p /srv/ministry-mapper/pb_data
cd /srv/ministry-mapper
git clone https://github.com/rimorin/ministry-mapper-be.git
cp ministry-mapper-be/.env.sample backend.env
```

Edit `backend.env`. A working production set looks like this (fill in your own values):

```bash
APP_ENV=production
PB_APP_URL=https://app.example.com
PB_ALLOW_ORIGINS=https://app.example.com

# First start only: read once, when the database is created
PB_ADMIN_EMAIL=
PB_ADMIN_PASSWORD=
PB_SMTP_HOST=
PB_SMTP_PORT=587
PB_SMTP_USERNAME=
PB_SMTP_PASSWORD=
PB_SMTP_SENDER_ADDRESS=
PB_SMTP_SENDER_NAME=Ministry Mapper
PB_HIDE_CONTROLS=true
PB_ENABLE_RATE_LIMITING=true
PB_OTP_ENABLED=true
GOOGLE_CLIENT_ID=
GOOGLE_CLIENT_SECRET=

# App email
MAILERSEND_API_KEY=
MAILERSEND_FROM_EMAIL=

# Restore from backup on a new server (see step 3)
LITESTREAM_REPLICA_URL=s3://<bucket>/production?endpoint=https://<s3-endpoint>&region=auto
LITESTREAM_ACCESS_KEY_ID=
LITESTREAM_SECRET_ACCESS_KEY=

# Optional
VAPID_PRIVATE_KEY=        # push notifications; see below
SENTRY_DSN=
LAUNCHDARKLY_SDK_KEY=
LAUNCHDARKLY_CONTEXT_KEY=production
OPENAI_API_KEY=
```

Four things catch people out:

- **`.env.sample` sets `APP_ENV=development`.** Change it to `production`, or no one receives app email.
- **Sign-in codes are off until you set `PB_OTP_ENABLED=true`.** The sign-in page offers a code first, so without it that button fails.
- **First-start variables apply once.** After the database exists, change those settings in the dashboard instead.
- **No admin email and password, no superuser.** Set `PB_ADMIN_EMAIL` and `PB_ADMIN_PASSWORD` before the first start, or create one later with `docker compose exec backend ./main superuser upsert <email> <password>`.

Every variable is explained in [Backend Setup](backend-setup.md#environment-variables).

### Run the backend and Litestream

Create `/srv/ministry-mapper/docker-compose.yml`. It runs the backend and the Litestream sidecar on the same `pb_data` folder:

```yaml
services:
  backend:
    build: ./ministry-mapper-be
    restart: unless-stopped
    env_file: backend.env
    ports:
      - "127.0.0.1:8080:8080"
    volumes:
      - /srv/ministry-mapper/pb_data:/app/pb_data

  litestream:
    image: litestream/litestream:0.5.20
    restart: unless-stopped
    user: root                # the backend writes pb_data as root
    stop_grace_period: 40s    # time to flush uploads on shutdown
    command: replicate -config /etc/litestream.yml
    environment:
      LITESTREAM_ACCESS_KEY_ID: ${LITESTREAM_ACCESS_KEY_ID}
      LITESTREAM_SECRET_ACCESS_KEY: ${LITESTREAM_SECRET_ACCESS_KEY}
    volumes:
      - /srv/ministry-mapper/pb_data:/data
      - ./litestream.yml:/etc/litestream.yml:ro
```

Put the two Litestream keys in a `.env` file next to the compose file, then write `litestream.yml` as shown in [step 3](#3-backups-with-litestream). Start both:

```bash
docker compose up -d --build
```

For push notifications, run `docker compose exec backend ./main vapid-keys` once the backend is up. Put the line it prints in `backend.env`, then run `docker compose up -d backend`. Never change the key afterwards: every device would have to turn notifications on again.

### Put it behind HTTPS

Realtime updates use server-sent events: one HTTP response that stays open and streams changes. Your proxy must not buffer it. With nginx:

```nginx
server {
    listen 443 ssl;
    http2 on;
    server_name api.example.com;

    ssl_certificate     /etc/letsencrypt/live/api.example.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/api.example.com/privkey.pem;

    location / {
        proxy_pass http://127.0.0.1:8080;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;

        proxy_buffering off;      # required for server-sent events
        proxy_cache off;
        proxy_read_timeout 1h;    # the stream stays open
    }
}
```

Get a certificate with Certbot (`sudo certbot --nginx -d api.example.com`) or your usual tool.

### First sign-in

1. Open `https://api.example.com/_/` and sign in with your admin email and password.
2. Check **Settings → Application → Application URL** is your frontend URL. Sign-in emails build their links from it.
3. Check **Settings → Mail settings** and send a test email.
4. Set up the sign-in providers you want under **Collections → users → Options**. Apple needs extra steps and its secret expires every six months; see [Backend Setup](backend-setup.md#sign-in-providers).

## 3. Backups with Litestream

Litestream copies every change to `data.db` to your bucket within seconds, and takes a full snapshot once a day. `data.db` holds all records and PocketBase's settings. (`auxiliary.db` only holds logs.)

Create `/srv/ministry-mapper/litestream.yml`:

```yaml
snapshot:
  interval: 24h
  retention: 168h        # how far back you can restore (s, m or h units)
dbs:
  - path: /data/data.db
    replica:
      type: s3
      bucket: <bucket>
      path: production
      endpoint: https://<s3-endpoint>   # leave out for AWS S3
      region: auto                      # your real region for AWS S3
      sync-interval: 10s                # the most data you can lose
      # Leave auto-recover off (see below).
```

Litestream reads the keys from `LITESTREAM_ACCESS_KEY_ID` and `LITESTREAM_SECRET_ACCESS_KEY`. Use the same bucket and path in the backend's `LITESTREAM_REPLICA_URL`.

**Optional heartbeat.** Add `heartbeat-url: <url>` and `heartbeat-interval: 10m` at the top of the file. Litestream calls the URL only while uploads succeed, so any heartbeat monitor (a Sentry cron monitor, Healthchecks.io) alerts you when backups stop.

!!! warning "Rules that keep backups usable"
    - **Leave `auto-recover` off.** In Litestream 0.5.18 it restarts numbering without checking the bucket and can leave the newest backup unrestorable.
    - **Only the backend restores.** Do not add a restore step to the Litestream container. Two restores write the same temporary file.
    - **Stop Litestream before a PocketBase dashboard restore.** That restore swaps every file in `pb_data`, and Litestream would keep reading the old database. Start Litestream again afterwards.

### Restore on a new server

Set `LITESTREAM_REPLICA_URL` and the two keys on the backend, and start with an empty `pb_data` volume. The backend's start script sees that `data.db` is missing, restores it from the bucket, checks it, and only then starts PocketBase. If the restore fails, the backend stops instead of starting empty. Litestream waits for `data.db`, then carries on from it, so start order does not matter.

Without `LITESTREAM_REPLICA_URL`, the backend creates an empty database, and that becomes the newest backup. You would then need a point-in-time restore from before it.

### Restore to a point in time

```bash
# Restore a copy into pb_data (time in UTC)
docker compose exec backend sh -c 'litestream restore \
  -timestamp 2026-11-10T12:00:00Z -integrity-check quick \
  -o /app/pb_data/restored.db "$LITESTREAM_REPLICA_URL"'

# Stop both containers, then swap the files
docker compose stop backend litestream
cd /srv/ministry-mapper/pb_data
mkdir pre-restore && mv data.db* pre-restore/
rm -rf .data.db-litestream
mv restored.db data.db
cd .. && docker compose start litestream backend
```

### Test your backups

Uploads working is not the same as a backup that restores. Run this weekly (for example from cron) and alert on failure:

```bash
docker compose exec -T backend sh -c 'litestream restore -integrity-check quick \
  -o /tmp/check.db "$LITESTREAM_REPLICA_URL"; rc=$?; rm -f /tmp/check.db*; exit $rc'
```

It runs in the backend container because a restore needs about as much memory as the database.

**If the heartbeat stops** and the Litestream logs repeat `monitor error` about an `ltx file`, Litestream's local tracking no longer matches the bucket. Stop Litestream, delete `/srv/ministry-mapper/pb_data/.data.db-litestream`, and start it again. It carries on from the latest file in the bucket and uploads a fresh snapshot.

## 4. Frontend

You need Node.js 24.15 or newer.

```bash
cd /srv/ministry-mapper
git clone https://github.com/rimorin/ministry-mapper-v2.git
cd ministry-mapper-v2
cp .env.example .env
```

Edit `.env`. Values are baked into the build, so change them and rebuild. All `VITE_` values reach the browser, so none of them are secrets.

```bash
VITE_SYSTEM_ENVIRONMENT=production
VITE_POCKETBASE_URL=https://api.example.com   # no trailing slash
VITE_GEOAPIFY_API_KEY=                        # map tiles, search, directions
VITE_PRIVACY_URL=                             # linked from sign-up
VITE_TERMS_URL=                               # linked from sign-up

# Optional
VITE_ABOUT_URL=
VITE_SENTRY_DSN=
VITE_LAUNCHDARKLY_CLIENT_ID=
VITE_UMAMI_SRC_URL=
VITE_UMAMI_WEBSITE_ID=
VITE_UMAMI_DOMAINS=
VITE_MAINTENANCE_MODE=false

# Build only, for Sentry source maps
SENTRY_AUTH_TOKEN=
SENTRY_ORG=
SENTRY_PROJECT=
```

Do not set `VITE_APP_VERSION`; the build takes it from `package.json`. [Frontend Setup](frontend-setup.md) explains each variable and the LaunchDarkly flags the frontend reads.

Build it:

```bash
npm ci
npm run build    # output goes to build/
```

### Serve it

The frontend is a progressive web app. Phones keep it installed and update it in the background, which sets three rules for your web server:

1. **Never cache `index.html` or `sw.js`.** If a cache holds them, phones stay on the old build.
2. **Cache `/assets/` for a long time.** Those file names contain a hash, so a new build never reuses a name.
3. **Keep old `/assets/` files for a while after each deploy.** A phone still running the previous build loads its screens from that build's files. If they are gone, those screens fail to load until the app reloads.

```nginx
server {
    listen 443 ssl;
    http2 on;
    server_name app.example.com;

    ssl_certificate     /etc/letsencrypt/live/app.example.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/app.example.com/privkey.pem;

    root /var/www/ministry-mapper;

    # index.html, sw.js and every app route: always check for a new copy
    location / {
        try_files $uri $uri/ /index.html;
        add_header Cache-Control "no-cache";
    }

    location /assets/ {
        try_files $uri =404;
        add_header Cache-Control "public, max-age=31536000, immutable";
    }
}
```

Deploy by copying the build over the old one without deleting, then prune asset files that no build has used for 30 days:

```bash
sudo rsync -a build/ /var/www/ministry-mapper/
sudo find /var/www/ministry-mapper/assets -type f -mtime +30 -delete
```

Run the `find` only right after a deploy: files in the new build were just written, so they are never older than 30 days at that moment.

If you add a Content Security Policy, allow your backend origin, `*.geoapify.com` (tiles, search, routing) and `https://assets.ministry-mapper.com` (icons and logos), plus Sentry, LaunchDarkly and your Umami host if you use them.

## 5. Check it works

1. `curl https://api.example.com/api/health` returns 200. Point an uptime monitor at it. A daily job checks the database itself and reports damage to Sentry; see [Monitoring](backend-setup.md#monitoring).
2. Open `https://app.example.com`, sign up, and confirm the verification email arrives.
3. A new instance has no congregations. In the dashboard, create a `congregations` record, then a `roles` record that links your user to it with the role `administrator`.
4. Sign in to the app. Add the congregation's household options before creating maps; new addresses take the default option.
5. Open the same map in two browsers and change an address in one. The other should update within a second or two. If it only updates on reload, something is buffering the event stream; see [Realtime updates](#realtime-updates-sse).

## Updating

Back up first (or confirm the Litestream heartbeat is healthy).

```bash
# Backend: migrations run on start
cd /srv/ministry-mapper/ministry-mapper-be && git pull
cd .. && docker compose up -d --build backend

# Frontend
cd /srv/ministry-mapper/ministry-mapper-v2 && git pull
npm ci && npm run build
sudo rsync -a build/ /var/www/ministry-mapper/
sudo find /var/www/ministry-mapper/assets -type f -mtime +30 -delete
```

Open pages pick up a new frontend build on their own. Both repositories deploy production from the `master` branch.

## Realtime updates (SSE)

Live changes reach every open browser over server-sent events at `/api/realtime`. There are no WebSockets. If anything between the browser and the backend buffers or compresses that response, updates arrive late or never, and neither side shows an error.

- **nginx**: `proxy_buffering off;` on the backend, as above.
- **Caddy, Traefik**: stream server-sent events without extra settings.
- **Apache**: turn off output buffering for the proxied host, and keep `mod_deflate` off the stream.
- **A CDN in front of the backend**: do not cache or transform `/api/realtime`.
- **Do not strip request headers.** Share-link visitors send their link in a `link-id` header, including on realtime subscriptions.

Some bulk actions, such as deleting a territory, deliberately send no realtime events. That is not a broken stream.

## Security checklist

- [ ] HTTPS on both hostnames
- [ ] `PB_ALLOW_ORIGINS` set to your frontend origin, not `*`
- [ ] `PB_HIDE_CONTROLS=true` and `PB_ENABLE_RATE_LIMITING=true` (or the same settings in the dashboard)
- [ ] Port 8080 reachable only from the proxy (`127.0.0.1:8080:8080` above)
- [ ] One backend per `pb_data`
- [ ] Litestream heartbeat and weekly restore test alerting someone
- [ ] Apple client secret renewal in the calendar, if you use Apple sign-in
- [ ] `.env` files kept out of Git

## Privacy

When you self-host, you are the data controller. Publish your own privacy policy and terms (`VITE_PRIVACY_URL`, `VITE_TERMS_URL`) and name the services that process your users' data:

- Geoapify: map tiles, address search, routing
- Your SMTP provider and MailerSend: email
- Your S3 storage provider: backups
- Google and Apple: sign-in, if enabled
- Sentry, LaunchDarkly, Umami: if enabled
- OpenAI: if enabled. The message digest summary sends message text; the assistant sends questions, looked-up data with names replaced by tokens, and attachments.
- Your hosting provider

State the retention rules the backend applies on its own: an account with no role is disabled after 7 days and deleted after 37; an account with no sign-in for 183 days is disabled, never deleted; assistant questions are deleted after 90 days; the audit log, which keeps the IP address and browser of each sign-in, after a year.

## Troubleshooting

**The app shows "Missing PocketBase URL".** `VITE_POCKETBASE_URL` was empty at build time. Set it and rebuild.

**Maps are blank or address search finds nothing.** Set `VITE_GEOAPIFY_API_KEY` and rebuild. A 401 from `geoapify.com` in the browser console means the key is wrong or over quota.

**CORS errors in the browser.** `PB_ALLOW_ORIGINS` must include the frontend origin exactly.

**Phones stay on an old version.** `index.html` or `sw.js` is being cached somewhere. Send them with `Cache-Control: no-cache`.

**Some screens fail to load right after a deploy.** The old `/assets/` files were deleted. Keep them for 30 days.

**The backend container restarts on a new server.** The Litestream restore failed. Check the backend logs, the bucket path and the keys.

**The Docker build is killed.** The server ran out of memory in the linker. Add swap, or build elsewhere.

Backend-specific problems (settings that do nothing, missing emails, sign-in providers) are covered in [Backend Setup](backend-setup.md#troubleshooting).

## Getting help

Open an issue on [ministry-mapper-be](https://github.com/rimorin/ministry-mapper-be/issues) or [ministry-mapper-v2](https://github.com/rimorin/ministry-mapper-v2/issues). Include the frontend version (shown in the app), the backend commit, your hosting setup, the full error and the steps to reproduce. Never paste keys or passwords. Self-hosting support is best effort from the community.
