# Deployment

This page helps you choose how to run Ministry Mapper. It explains the parts, what each one needs, and which outside services are optional. For the steps, see:

- [Self-hosting guide](self-hosting.md): run the whole thing yourself, end to end
- [Backend Setup](backend-setup.md): every backend setting, job and flag
- [Frontend Setup](frontend-setup.md): frontend variables, build and hosting options

## Two ways to use it

### Use the hosted service

Most congregations should use [ministry-mapper.com](https://ministry-mapper.com). There is nothing to install or maintain. Create an account, then ask your congregation's administrator to give you access. See [Get started](getting-started.md).

### Host it yourself

Ministry Mapper is open source, so you can run your own copy. You then own the servers, the backups, the updates and the privacy duties for your users' data. Only do this if you have someone who can run a Linux server and keep it patched.

## The parts

| Part | What it is | Repository |
|---|---|---|
| Backend | A Go program built on PocketBase. It stores the data, checks who may do what, sends realtime updates and runs the scheduled jobs. | [ministry-mapper-be](https://github.com/rimorin/ministry-mapper-be) |
| Frontend | A React app. The build is a folder of static files. | [ministry-mapper-v2](https://github.com/rimorin/ministry-mapper-v2) |
| Backups | Litestream copies the database to an S3-compatible bucket. | [ministry-mapper-litestream](https://github.com/rimorin/ministry-mapper-litestream) |

The backend keeps all of its state in one folder, `pb_data/`. The database is SQLite inside that folder, so there is no separate database server. That one fact shapes most of the choices below.

## What the backend needs

Any host works if it can do all of these:

- **Run a Docker container** built from the repository's `Dockerfile`. The image is `linux/amd64` only.
- **Keep a persistent volume** at `/app/pb_data`. Without it, a redeploy wipes the database.
- **Stay on all the time.** The scheduled jobs (link cleanup, digests, reports) only run while the process runs. Hosts that put idle apps to sleep do not work.
- **Run one instance.** SQLite has one writer, so scale up (more CPU and RAM), not out. Do not run replicas against the same `pb_data`.
- **Build with enough memory.** A cold build peaks at about 1.8 GB in the Go linker. On a small server, add swap or build the image somewhere else.
- **Pass server-sent events through.** Realtime updates use one long-lived HTTP response. A proxy that buffers it delays updates. See [Realtime updates](self-hosting.md#realtime-updates-sse).

Good fits are a small VPS with Docker and a reverse proxy, or a self-hosted platform such as [Coolify](https://coolify.io) that builds from a Dockerfile and mounts volumes.

## What the frontend needs

Any static host works if it can:

- Serve `index.html` for every unknown path, so the app's router can handle it.
- Send `index.html` and `sw.js` with no caching, so phones pick up new builds.
- Keep older hashed files in `/assets/` for a while after each deploy. A phone still on the last build loads its screens from those files.

The [Self-hosting guide](self-hosting.md#4-frontend) has an nginx example that does all three.

## Outside services

| Service | What it does | Needed? |
|---|---|---|
| S3-compatible storage (Cloudflare R2, AWS S3, Backblaze B2, MinIO) | Holds the Litestream backups | Strongly recommended |
| SMTP server | PocketBase's sign-in mail: verification, password reset, email change, one-time codes | Yes, for email sign-in |
| [MailerSend](https://www.mailersend.com) | The app's own mail: digests, reports, account notices | Yes, if you want those emails |
| [Geoapify](https://www.geoapify.com) | Map tiles, address search, and walking or driving directions | Yes, for maps |
| Google sign-in | "Continue with Google" | Recommended: the button always shows |
| Apple sign-in | "Continue with Apple" | Optional: the button shows only when the backend offers it |
| [LaunchDarkly](https://launchdarkly.com) | Feature flags | Optional, but the assistant and the publisher role need it |
| [OpenAI](https://openai.com) | The admin assistant and the message digest summary | Optional |
| [Sentry](https://sentry.io) | Error tracking, backend and frontend | Optional |
| [Umami](https://umami.is) | Privacy-friendly page analytics | Optional |

[Backend Setup](backend-setup.md) and [Frontend Setup](frontend-setup.md) list the variable for each service and what happens when you leave it out.

## How the official instance runs

ministry-mapper.com runs the backend as a Docker container on a VPS, with Litestream as a sidecar sending backups to Cloudflare R2, and Cloudflare in front for DNS and caching. The frontend is a static build served by nginx. A push to the frontend's `master` branch runs the release workflow, which tags a version and then triggers the deploy. The backend has no version numbers; its `master` branch is what runs in production.

## Next steps

Ready to run it yourself? Go to the [Self-hosting guide](self-hosting.md).
