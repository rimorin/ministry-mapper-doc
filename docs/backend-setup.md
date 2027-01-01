# Backend setup

This page is the reference for the backend ([ministry-mapper-be](https://github.com/rimorin/ministry-mapper-be)): how to build and run it, every environment variable, sign-in providers, email, flags, AI features and scheduled jobs. For a full walk-through that also covers the reverse proxy, backups and the frontend, see the [Self-hosting guide](self-hosting.md).

## Stack

- **Go 1.27** (`go 1.27.5` in `go.mod`)
- **PocketBase 0.43**: database, auth, REST API, realtime and the admin dashboard at `/_/`
- **SQLite**, stored in `pb_data/`. The driver is pure Go, so the binary builds with `CGO_ENABLED=0`.

Everything the backend keeps lives in `pb_data/`: `data.db` holds the records and PocketBase's settings, and `auxiliary.db` holds the logs.

## Run it locally

You need Go 1.27, and the `sqlite3` command-line tool if you want to run the integration tests.

```bash
git clone https://github.com/rimorin/ministry-mapper-be.git
cd ministry-mapper-be
./scripts/install.sh      # downloads Go modules and installs the pre-push hook
cp .env.sample .env       # set PB_ADMIN_EMAIL and PB_ADMIN_PASSWORD at least
./scripts/start.sh        # loads .env and runs `go run main.go serve`
```

The API runs at `http://localhost:8090` and the dashboard at `http://localhost:8090/_/`. Migrations run on start, and the first start creates the superuser from those two variables. Without `LAUNCHDARKLY_SDK_KEY`, every job flag counts as on, so the jobs run locally too.

## Run it with Docker

```bash
docker build -t ministry-mapper-be .
docker run -d \
  --name ministry-mapper-be \
  --restart unless-stopped \
  -p 8080:8080 \
  -v /srv/ministry-mapper/pb_data:/app/pb_data \
  --env-file .env \
  ministry-mapper-be
```

What the image does:

- **Builds** in `golang:1.27.5-alpine3.25` with `CGO_ENABLED=0 GOOS=linux GOARCH=amd64`. There is no arm64 build.
- **Runs** on `alpine:3.25` with `tzdata`, `curl` and the `litestream` 0.5.20 binary. It holds the `main` binary and the `templates/` folder (email templates, read by relative path).
- **Starts** with `docker-entrypoint.sh`. If `LITESTREAM_REPLICA_URL` is set and `pb_data/data.db` is missing, it restores the database from the backup first. Then it runs `./main serve --http=0.0.0.0:8080`.
- **Listens** on port **8080** (local `go run` uses 8090).
- **Runs as root** and has no `HEALTHCHECK`. Set the health check on your platform: `GET /api/health`.

!!! warning "Mount `/app/pb_data` on a persistent volume"
    That folder is the whole application state. Without a volume, removing the container deletes the database.

`.dockerignore` is an allow-list, so `.env` and local database copies never enter the build. A cold build peaks at about 1.8 GB of memory in the Go linker; give the build host more than 2 GB of RAM or swap, or build elsewhere and pull the image.

## Environment variables

Nothing stops the server from starting with an empty `.env`, but several features stay off until you set their variables.

!!! warning "Two kinds of variables"
    **Runtime** variables are read by the running server. Change one and restart.

    **First start only** variables are read by migrations, which run once per database. After the first start, editing them does nothing. Change the setting in the dashboard at `/_/` instead.

### Runtime

| Variable | What it does | If unset |
|---|---|---|
| `APP_ENV` | `development`, `staging` or `production`. Sets the Sentry environment. Outside production, app email subjects get a prefix such as `[STAGING]` and only `EMAIL_ALLOWLIST` receives app email. | `production` |
| `EMAIL_ALLOWLIST` | Outside production, the only recipients of app email: addresses or `@domain` entries, comma-separated. Sign-in mail is not affected. | Nobody gets app email outside production |
| `PB_APP_URL` | Frontend URL. Used for links in app emails, as the target of the Apple sign-in redirect, and as the contact in push notifications (Apple accepts only `https`). Also seeds the Application URL on first start (see [below](#application-url)). | Apple sign-in fails; email links break |
| `PB_ALLOW_ORIGINS` | CORS origins, comma-separated. Set it to your frontend origin. | `*` |
| `MAILERSEND_API_KEY`, `MAILERSEND_FROM_EMAIL` | Send the app's own email. Both are needed. The sender name is always "Ministry Mapper". | Digests, reports and notices fail to send |
| `LAUNCHDARKLY_SDK_KEY` | LaunchDarkly server-side SDK key. | No client; flags use their defaults (see [Feature flags](#feature-flags)) |
| `LAUNCHDARKLY_CONTEXT_KEY` | Key of the LaunchDarkly context (kind `environment`) used for job and AI-summary flags, for example `production`. Set it whenever you set the SDK key. | |
| `OPENAI_API_KEY` | Turns on the AI features, together with their flags. | AI features off |
| `ASSISTANT_ENABLED` | `true` turns the assistant on in the backend when LaunchDarkly is not set up. | Off |
| `SENTRY_DSN` | Backend error tracking. | Sentry off |
| `VAPID_PRIVATE_KEY` | Signs push notifications; make it with [`vapid-keys`](#console-commands). Never change it later: every device would stop getting notifications until its user turns them on again. | No notifications |
| `SOURCE_COMMIT` | Commit SHA, logged at start and used as the Sentry release. Most platforms inject it. | `development-build` |
| `LITESTREAM_REPLICA_URL` | Docker only. The Litestream backup to restore from when `data.db` is missing, for example `s3://bucket/path?endpoint=https://<s3-endpoint>&region=auto`. | No restore; an empty database is created |
| `LITESTREAM_ACCESS_KEY_ID`, `LITESTREAM_SECRET_ACCESS_KEY` | Docker only. Credentials for that bucket. | |

!!! danger "`.env.sample` sets `APP_ENV=development`"
    If you copy the sample for a live server, change it to `production` or remove it. Otherwise the app sends its email only to `EMAIL_ALLOWLIST`, which is empty by default, so nobody gets digests or reports.

### First start only

| Variable | What it does | Fallback |
|---|---|---|
| `PB_ADMIN_EMAIL`, `PB_ADMIN_PASSWORD` | The first superuser for the dashboard. Both are needed. Skipped if that email already exists. | No superuser; create one with `./main superuser upsert <email> <password>` |
| `PB_APP_NAME` | App name in PocketBase settings. | `Ministry Mapper` |
| `PB_APP_URL` | Seeds the Application URL setting. | A placeholder domain |
| `PB_SMTP_HOST`, `PB_SMTP_PORT`, `PB_SMTP_USERNAME`, `PB_SMTP_PASSWORD` | SMTP server for PocketBase's sign-in mail. SMTP is always switched on, so set real values. | `smtp.gmail.com`, `587`, placeholders |
| `PB_SMTP_SENDER_ADDRESS`, `PB_SMTP_SENDER_NAME` | Sender of sign-in mail. | `support@ministry-mapper.com`, `MM Support` |
| `PB_HIDE_CONTROLS` | Hides the dashboard's collection editing controls. | `false` |
| `PB_ENABLE_RATE_LIMITING` | Turns on the rate-limit rules the migration writes (for example 3 sign-in attempts per 5 seconds). | `false` |
| `PB_OTP_ENABLED`, `PB_MFA_ENABLED` | Email one-time codes, and a code as a second step after a password. Turn codes on: the sign-in page offers them first, and invited people need one unless they use Google or Apple. Only the exact lowercase string `true` turns them on. | Off |
| `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET` | Adds the Google provider. Both are needed. Not in `.env.sample`. | No Google provider |

Where to change first-start settings later, in the dashboard at `/_/`:

- App name, Application URL, hide controls: **Settings → Application**
- SMTP and sender: **Settings → Mail settings**
- Rate limits: **Settings → Application → Rate limiting**
- OTP, MFA, OAuth2 providers: **Collections → users → edit collection → Options**

## Application URL

PocketBase builds the links in its sign-in emails (verification, password reset, email change) from the **Application URL** setting stored in the database, not from `PB_APP_URL`. The first start copies `PB_APP_URL` into that setting. After that the two are separate:

- The jobs and the Apple callback read `PB_APP_URL` from the environment.
- Sign-in emails read **Settings → Application → Application URL**.

If sign-in email links point at the wrong host, fix the setting in the dashboard. Keep both pointing at your frontend.

## Email

The backend sends email two ways. Configuring one does not cover the other.

| Path | Sends | Configure with |
|---|---|---|
| PocketBase SMTP | Verification, password reset, email change, one-time codes | `PB_SMTP_*` on first start, then **Settings → Mail settings** |
| MailerSend | Message, note and new-address digests; monthly and on-demand reports; invitations and role notices; notices when a link is given to an account; account warnings | `MAILERSEND_API_KEY` and `MAILERSEND_FROM_EMAIL` |

`APP_ENV` and `EMAIL_ALLOWLIST` only filter MailerSend email. Sign-in mail always goes out.

## Sign-in providers

### Google

1. In Google Cloud, create an OAuth client of type "Web application".
2. Add `https://<your-frontend>/auth/callback` as an authorised redirect URI. The frontend finishes the sign-in on that page.
3. Give the backend the client ID and secret: set `GOOGLE_CLIENT_ID` and `GOOGLE_CLIENT_SECRET` before the first start, or add the Google provider in the dashboard later.

The frontend always shows the Google button, so set this up or users will see a button that fails.

### Apple

Apple replies with a form post, which the web app cannot read. So Apple returns to the backend route `POST /auth/apple/callback`, which redirects to `PB_APP_URL/auth/callback`.

1. In your Apple Developer account, create a Services ID and a Sign in with Apple key.
2. Add `https://<your-backend>/auth/apple/callback` as the Services ID's return URL.
3. In the dashboard, add the Apple provider to the `users` collection. Use PocketBase's generator there to make the client secret from your Team ID, Key ID and private key.
4. Make sure `PB_APP_URL` is set on the backend. Without it the callback returns 503.

The frontend shows the Apple button only when the backend lists the Apple provider, so it appears once step 3 is done.

!!! warning "The Apple client secret expires"
    Apple client secrets last at most six months. Put a reminder in your calendar and generate a new one in the dashboard before it lapses, or Apple sign-in stops working.

## Feature flags

The backend reads LaunchDarkly flags. Without `LAUNCHDARKLY_SDK_KEY` there is no client, and each flag uses its default.

- Each [scheduled job](#scheduled-jobs) has its own flag, on by default. The flag is read each time the job fires, so a change applies on the next run.
- `enable-report-ai-summary` turns on the AI summary in the message digest. Off by default.
- `enable-admin-assistant` turns on the admin assistant, per user and congregation. Off by default; `ASSISTANT_ENABLED=true` turns it on without LaunchDarkly.

The frontend reads its own flags with the client-side ID (`maintenance-mode`, `enable-admin-assistant`, `enable-publisher-role`, `enable-member-invite`); see [Frontend Setup](frontend-setup.md).

## AI features

Both features use OpenAI and need `OPENAI_API_KEY`. Without the key they are off, whatever the flags say.

**Summary in the message digest.** The message digest can open with a short overview and to-do list. This needs the key and the `enable-report-ai-summary` flag, which is off without LaunchDarkly. If the call fails, the email goes out without the summary. Reports and the notes digest use no AI.

**Admin assistant.** Staff can ask questions about their congregation and have it prepare changes for them to confirm (`/assistant/*` routes). It needs the key and the `enable-admin-assistant` flag in both the backend and the frontend. The frontend only shows the assistant when its LaunchDarkly flag is on, so in practice it needs LaunchDarkly. Questions are kept for 90 days, then deleted by a job.

!!! warning "What goes to OpenAI"
    The digest summary sends the text of unread messages. The assistant sends the question, the congregation data it looks up (people's names are replaced by tokens) and any photo or file the admin attaches. List OpenAI as a sub-processor in your privacy policy, or leave `OPENAI_API_KEY` unset.

## Scheduled jobs

All times are UTC. Each job runs only while its flag is on.

| Job | Flag | Schedule | What it does |
|---|---|---|---|
| `cleanUpAssignments` | `enable-assignments-cleanup` | Every 5 minutes | Removes expired share links |
| `processMessages` | `enable-message-processing` | Every 30 minutes | Emails administrators a digest of unread messages |
| `processNotes` | `enable-note-processing` | Hourly | Emails administrators a digest of changed address notes |
| `generateMonthlyReport` | `enable-monthly-report` | 18:00 on the 1st | Emails the Excel report for the previous month to administrators |
| `processUnprovisionedUsers` | `enable-unprovisioned-user-processing` | Daily 18:00 | Accounts with no role: warns on days 3 and 6, disables on day 7, deletes on day 37. Deletes an account whose invitation ended, without a warning |
| `processInactiveUsers` | `enable-inactive-user-processing` | Daily 18:30 | Warns at 91 and 152 days without sign-in, disables at 183 days. Never deletes. |
| `expireInvites` | `enable-invite-expiry` | Daily 18:45 | Ends invitations nobody accepted within 14 days |
| `processNewAddresses` | `enable-new-addresses-notification` | Daily 19:00 | Emails a digest of addresses added in the app in the last 24 hours |
| `cleanUpAssistantQuestions` | `enable-assistant-cleanup` | Daily 19:30 | Deletes assistant questions older than 90 days |
| `cleanUpAuditLog` | `enable-audit-cleanup` | Daily 19:45 | Deletes audit log rows older than a year |
| `checkDatabaseIntegrity` | `enable-db-integrity-check` | Daily 20:15 | Checks `data.db` for damage (see [Monitoring](#monitoring)) |
| `pingRealtimeClients` | `enable-realtime-ping` | Every minute | Pings each open realtime connection, so Cloudflare does not close it after 125 quiet seconds |

Map and territory progress is not a job. A database hook recalculates it whenever an address's status or not-home count changes.

## Monitoring

- `GET /api/health`: PocketBase's own check. Returns 200 while the process is up and does not touch the database. Use it for your platform's health check and uptime monitor.
- **Database check**: the `checkDatabaseIntegrity` job runs SQLite `PRAGMA quick_check` on `data.db` once a day and reports damage to Sentry and the logs. Litestream copies damaged pages into the backups like any other change, and the [example setup](self-hosting.md#3-backups-with-litestream) keeps only 7 days. So act within the week: [restore to a point in time](self-hosting.md#restore-to-a-point-in-time) before the damage.
- **Sentry**: set `SENTRY_DSN`. The environment comes from `APP_ENV` and the release from `SOURCE_COMMIT`. Production samples 20% of traces, staging 50%; any other environment turns on debug output. PocketBase log entries are also forwarded to Sentry Logs.
- **Logs**: PocketBase stores request and app logs in `pb_data/auxiliary.db`. Read them in the dashboard under **Logs**, or with `docker logs`.
- **Audit log**: the `audit_log` collection records who changed what, sign-ins included. Read it in the dashboard under **Collections**. See [Audit logs](data-models.md#audit-logs).

## API routes

PocketBase provides the standard collection API (`/api/collections/...`) and realtime (`/api/realtime`). The backend adds these routes, all `POST` unless marked. Access rules are checked in Go, not only in collection rules.

| Route | Who may call it |
|---|---|
| `/auth/apple/callback` | Apple's form post |
| `/link/map` | Share link (`link-id` header) |
| `/map/addresses`, `/address/update`, `/address/add` | Account or share link |
| `/assignments/mine`, `/push/key`, `/push/subscribe`, `/push/unsubscribe` | Any signed-in account |
| `/territory/link`, `/assistant/ask`, `/assistant/history`, `/assistant/feedback` | Staff (administrator, conductor or read_only) |
| `/territory/reset`, `/territory/delete`, `/assignment/assignees` | Administrator or conductor |
| `/map/add`, `/map/reset`, `/map/codes`, `/map/code/add`, `/map/code/delete`, `/map/code/rename`, `/map/codes/update`, `/map/floor/add`, `/map/floor/remove`, `/map/territory/update`, `/maps/sequence`, `/options/update`, `/user/search`, `/user/invite`, `/messages/inbox`, `/report/generate` | Administrator |

When a request carries a `link-id` header, the link decides access, even if the caller is also signed in. The backend repository's readme describes each route in more detail.

## Console commands

The binary includes PocketBase's commands (`serve`, `superuser`, `migrate`) plus two of its own. Inside the container, run them with `docker exec ministry-mapper-be ./main <command>`; locally, with `go run . <command>`.

`vapid-keys` prints a new `VAPID_PRIVATE_KEY=` line for push notifications. Run it once and keep the key; the public key is worked out from it.

```bash
./main fix-sequences                 # dry run: report problems, write nothing
./main fix-sequences --apply         # repair them
./main fix-sequences --map <map_id>  # check one map
```

`fix-sequences` repairs maps where two address codes share a column `sequence`, or one code has two. Maps without a clear column direction are skipped unless you add `--include-unclear`. With `--apply`, it records what it changed in the audit log.

## Migrations

`serve` applies pending migrations on every start, so an update needs no migration step. Do not edit or delete files in `migrations/`. Schema files are generated from dashboard edits only when the server runs through `go run`, never in a built binary.

## Tests

```bash
go test ./...        # unit tests
./scripts/test.sh    # integration tests; needs the sqlite3 CLI
```

`test.sh` builds a fresh test database from seed data, runs the tests tagged `testdata`, then deletes the database. It clears the production variables first, so real credentials never reach the test database. The pre-push hook runs both suites.

## Troubleshooting

**An environment change did nothing.** It is probably a first-start variable. Change the setting in the dashboard instead.

**Admin login fails.** `PB_ADMIN_*` only applied on the first start. Create a new superuser with `./main superuser create <email> <password>`.

**No digests or reports arrive.** Check `APP_ENV` is `production` (or unset), both MailerSend variables are set, and the job's flag is on.

**Sign-in email links go to the wrong site.** Fix **Settings → Application → Application URL**.

**The Apple button does not show.** The Apple provider is not set up on the `users` collection.

**Apple sign-in stopped working.** The client secret has probably expired. Generate a new one in the dashboard.

**The message digest has no summary.** You need `OPENAI_API_KEY` and the `enable-report-ai-summary` flag, which is off without LaunchDarkly.

**"Database is locked".** Make sure only one backend process uses the `pb_data` folder.
