# Architecture Overview

Ministry Mapper has two parts:

- **Front end** — a React app, built to static files and installable as a PWA. Repository: `ministry-mapper-v2`.
- **Backend** — a Go program built on PocketBase, with an embedded SQLite database. Repository: `ministry-mapper-be`.

This page describes production as of front end **v2.17.2** and backend PocketBase **v0.43.0**.

## System Diagram

```
┌──────────────────────────────────────────────────────────────────┐
│ Browser / installed PWA                                          │
│ React app: staff shell, publisher "My Maps", share-link map page │
└───────┬───────────────────────────────┬──────────────────────────┘
        │ REST + realtime (SSE)         │ direct from the browser
        │                               ▼
        │                    Geoapify (tiles, search, routes)
        │                    LaunchDarkly, Sentry, Umami
┌───────▼──────────────────────────────────────────────────────────┐
│ Backend container (port 8080)                                    │
│                                                                  │
│  PocketBase: auth, collection CRUD, realtime, admin dashboard    │
│  Custom routes   /map/* /territory/* /address/* /assistant/* ... │
│  Hooks           access scope, progress, audit logs, emails      │
│  Scheduler       9 cron jobs, each behind a LaunchDarkly flag    │
│  Assistant       OpenAI-backed Mapper Assistant                  │
│                                                                  │
│  SQLite in /app/pb_data ──── Litestream ────► Cloudflare R2      │
└───────┬──────────────────────────────────────────────────────────┘
        ▼
  MailerSend (app email), SMTP (sign-in email), OpenAI,
  LaunchDarkly, Sentry
```

Every custom route is a `POST` with a JSON body, except `GET /api/db-health`. Plain
collection reads and writes use PocketBase's own REST API at
`/api/collections/{collection}/records`.

## Technology Stack

### Backend

| Layer | Technology | Version | Notes |
|-------|-----------|---------|-------|
| Language | Go | 1.27.4 | |
| Framework | PocketBase | 0.43.0 | Auth, CRUD, realtime, admin UI and migrations |
| Database driver | `modernc.org/sqlite` | 1.62.0 | Pure Go, so the image builds with `CGO_ENABLED=0` |
| Query builder | `pocketbase/dbx` | 1.14.0 | Raw SQL for aggregates and access checks |
| Validation | ozzo-validation | 4.4.1 | |
| CLI | Cobra | 1.10.2 | `serve` and `fix-sequences` |
| Error tracking | sentry-go | 0.50.0 | |
| Email | mailersend-go | 1.11.0 | Digests, reports and notices |
| Feature flags | LaunchDarkly go-server-sdk | 7.23.1 | |
| Reports | Excelize | 2.11.1 | Excel workbooks |
| AI | openai-go | 3.111.0 | Report summaries and the Mapper Assistant |
| Container | Docker | `golang:1.27.4-alpine` → `alpine:3.24` | Includes the Litestream 0.5.18 binary for restores |

### Front End

| Layer | Technology | Version | Notes |
|-------|-----------|---------|-------|
| Runtime | Node.js | >= 24.15 | Build toolchain only; CI uses Node 26 |
| UI library | React | 19.3.1 | With the React Compiler (`babel-plugin-react-compiler` 1.0) |
| Language | TypeScript | 7.0.2 | `strict` mode |
| Build tool | Vite | 8.3.8 | Rolldown-based |
| Routing | wouter | 3.13.0 | |
| State | React hooks and narrow contexts | – | No state library |
| Styling | Tailwind CSS | 4.3.5 | Theme tokens in `src/index.css`; no `tailwind.config` |
| Components | shadcn/ui on Base UI (`@base-ui/react`) | 1.9.0 | Style `base-vega`; no Radix, no Bootstrap |
| Icons | lucide-react | 1.77.0 | |
| Animation | motion | 14.14.0 | |
| Modals | NiceModal (`@ebay/nice-modal-react`) | 1.2.13 | |
| Forms | react-hook-form | 7.92.0 | No schema library |
| Maps | Leaflet + react-leaflet | 1.9.4 / 5.0.0 | |
| Long lists | react-window | 2.5.3 | |
| Drag and drop | @dnd-kit | core 6.3.1 | Reordering options and maps |
| Translation | i18next + react-i18next | 27.2.2 / 18.0.3 | 8 languages: en, es, id, ja, ko, ms, ta, zh |
| Offline storage | idb (IndexedDB) | 8.0.4 | Address cache and offline write queue |
| Backend SDK | PocketBase JS SDK | 0.29.0 | |
| Feature flags | launchdarkly-react-client-sdk | 3.9.4 | |
| Error tracking | @sentry/react | 11.16.0 | |
| PWA | vite-plugin-pwa | 2.0.0 | `generateSW`, auto-update |
| Tests | Vitest | 5.1.1 | jsdom |
| Lint and format | Oxlint / Oxfmt | 1.96.0 / 0.81.0 | No ESLint or Prettier |

## External Services

| Service | Used by | Purpose |
|---------|---------|---------|
| **LaunchDarkly** | Both | Backend: one flag per cron job, `enable-report-ai-summary` and `enable-admin-assistant`. Front end: `enable-publisher-role`, `enable-admin-assistant` and a maintenance-mode flag |
| **OpenAI** | Backend | Optional AI summaries in report and digest emails, and the Mapper Assistant. Needs `OPENAI_API_KEY` |
| **MailerSend** | Backend | Digests, reports, role notices and link notices |
| **SMTP** | Backend | PocketBase's own email: verification, password reset, OTP codes |
| **Sentry** | Both | Errors. Projects `ministry-mapper-fe` and `ministry-mapper-be` |
| **Umami** | Front end | Self-hosted, privacy-friendly analytics. Off unless `VITE_UMAMI_SRC_URL` and `VITE_UMAMI_WEBSITE_ID` are both set |
| **Geoapify** | Front end | Map tiles (`osm-carto`), address autocomplete, and walking or driving routes. One key: `VITE_GEOAPIFY_API_KEY` |
| **Google, Apple** | Backend | OAuth2 sign-in, configured per environment in the PocketBase dashboard |
| **Cloudflare** | Hosting | DNS and CDN; R2 stores the Litestream database backups |

## Data Model

```
Congregation
 ├── Territory ── Map ── Address ── Address Option ──► Option
 │                 ├── Assignment (share link, given to accounts)
 │                 └── Message
 ├── Option (household types)
 ├── Role ◄── User
 ├── Group (members for the member picker)
 └── Audit logs, assistant history
```

Almost every record belongs to one congregation, and access checks start there. See
[Data Models & Schema](data-models.md) for each collection and its fields.

## Front End

### Routes

| Path | Page |
|------|------|
| `/` | Sign-in; once signed in, the staff shell (`src/pages/admin`), or the publisher page (`src/pages/publisher`) for an account whose only role is publisher |
| `/signup` | Create an account |
| `/forgot` | Ask for a password reset |
| `/map/:id` | The map page for a share link. `:id` is the link token |
| `/usermgmt` | Email verification and password reset landing page |
| `/auth/callback` | Finishes Google and Apple sign-in |
| `*` | Not found |

Every page is lazy-loaded.

### Code Layout

```
src/
├── pages/           routes; admin/ is the staff shell, publisher/ the "My Maps" page
├── components/
│   ├── ui/          shadcn primitives on Base UI
│   ├── common/      app-wide composites (list panel, member picker, assistant dock)
│   ├── navigation/  lists, map views, People screen
│   ├── modal/       dialogs, sheets and assistant cards
│   ├── table/       the address grid
│   ├── map/         Leaflet pieces
│   └── form/, middlewares/, statics/
├── hooks/           business logic as useX hooks (useAdminData, useMyLinks,
│                    useSmartSync, useRealtime, useAssistant, ...)
├── utils/           pocketbase.ts, smartsync.ts, appUpdate.ts, analytics.ts,
│                    assistantActions.ts, policies.ts, constants.ts
├── lib/             launchdarkly.ts, motion.ts
└── i18n/            8 locales, loaded on demand
```

### State and Data Flow

There is no state library. State lives in page-level containers. Logic sits in hooks
that receive setters. Contexts are small and purpose-built. Preferences go to
`localStorage`; address data and queued edits go to IndexedDB.

A user action flows like this: a component calls a hook; the hook calls a helper in
`src/utils/pocketbase.ts`; the backend checks access, saves, and runs its hooks; the
change comes back to every open client over realtime.

Two rules keep requests cheap and correct:

- Server logic is called through `callFunction(path, {method, body})`, which posts to a custom route.
- Every list or subscribe call names its `fields` and a `requestKey`. Reads and updates retry on transient errors through `withRetry`.

### Offline Edits (SmartSync)

Address changes from the map page and the staff shell do not go straight to the
server. They go into an IndexedDB queue first (`src/utils/smartsync.ts`, database
`ministry-mapper-smartsync`). So a publisher in a lift lobby with no signal can keep
working.

- The queue is flushed when the device is online. Each queued change is one request to `/address/update` or `/address/add`, which saves the address and its household options together.
- Failed sends retry with exponential backoff (15 seconds up to 5 minutes, with jitter). A change that fails 3 times is dropped. A `401` stops the flush and keeps the queue.
- A change that was mid-send when the app closed is retried on the next start.
- Addresses are cached for up to 7 days, so a map reopens offline.

### App Updates

The service worker (`vite-plugin-pwa`, `generateSW`) takes over open pages as soon
as a new build is deployed. The new build then loads at a natural break
(`src/utils/appUpdate.ts`):

- when the user taps **Reload** on the update toast;
- when the user returns after 30 minutes or more away;
- on the next screen change, such as opening another address or switching map view.

Automatic reloads wait while the device is offline, a dialog is open, or a text field
has focus. An optional `minVersion` in `package.json` is published in `version.json`;
a client older than it drops its cached app and reloads at once.

### Feature Flags in the Browser

LaunchDarkly must not delay the first paint. `src/lib/launchdarkly.ts` waits a short
time for flags, then renders with all flags off. A signed-in account is a `user`
context keyed by its id, with its roles, congregation and group names. Signed-out
visitors, share-link visitors included, share one `anonymous` key.

## Authentication

| Method | How it works |
|--------|-------------|
| Email and password | PocketBase password auth on the `users` collection |
| Email OTP | A 4-digit code, valid for 180 seconds. Only when `PB_OTP_ENABLED` is `true` on first setup |
| MFA | A second factor by email OTP, skipped for OAuth2 sign-in. Only when `PB_MFA_ENABLED` is `true` on first setup. No authenticator apps, no backup codes |
| Google OAuth2 | Full-page redirect to Google, back to `/auth/callback` |
| Apple OAuth2 | Apple posts its reply to the backend's `/auth/apple/callback`, which redirects to `/auth/callback`. The button shows only when the backend offers Apple |
| Share link | No account. The link token travels in the `link-id` header |

Notes:

- OAuth2 uses the front end's own `startOAuth2Flow` / `completeOAuth2Flow` instead of the SDK's `authWithOAuth2`. The SDK waits for the code on a realtime connection, and iOS drops that connection when a Home Screen app is suspended behind the provider's sign-in page.
- An OAuth2 email matches an existing account regardless of letter case.
- A sign-in lasts 30 days.
- A disabled account cannot sign in (`users` auth rule `disabled = false`). Disabling an account also cancels its existing tokens.

## Access Control

### Roles

An account's role in a congregation is a row in `roles`.

| Who | What they can do |
|-----|-----------------|
| **administrator** | Everything: maps, floors, codes, territories, congregation settings, household options, roles, groups, reports, account search |
| **conductor** | All read access, plus share links and quick links, changing who a link is given to, and resetting or deleting territories |
| **read_only** | Read the congregation's territories, maps, addresses and messages; make quick links |
| **publisher** | No congregation data. Sees only the links given to the account, under **My Maps** |
| **Share-link holder** | Read and update the addresses of one map until the link expires. No account needed |

Administrator, conductor and read_only are the **staff** roles. A publisher has a
role row but is never treated as staff. Any staff role, or a valid link for the map,
may update and add addresses.

The front end shows the publisher role, the member picker, **My Maps** and the
**People** screen only when the per-congregation `enable-publisher-role` flag is on.
The backend does not check this flag.

### How Checks Work

1. **API rules stay basic.** A rule only says "signed in" or "has a `link-id`". The real scope lives in Go hooks, so list, view, realtime and `?expand=` all apply the same checks.
2. **Lists are pruned after the query.** The ids named in the client's filter must all be allowed, and the returned rows are then trimmed to the caller's scope. A filter such as `map="mine" || id!=""` names one allowed id but would match every row, so the pruning is what stops it.
3. **A link beats a role.** When a request carries a `link-id`, only the link check decides. An expired link or one for another map is refused even if the same request also carries a valid administrator token. A link covers one map, so a list naming two maps is refused.
4. **The last administrator stays.** A role change or removal that would leave a congregation without an enabled administrator is refused.
5. **The server names the actor.** Clients cannot set `created_by` or `updated_by`. The server uses the signed-in account's name, or the link's `publisher` name.
6. **Records stay in their congregation.** Moving a map, territory, role, message or group to another congregation is refused.

The link token is the `assignments` record id. Go code reads the header as `link-id`;
PocketBase rule expressions see it as `@request.headers.link_id`.

### Publishers and "My Maps"

A link can be given to up to 20 accounts (`assignments.assignees`). Each account
must belong to the congregation. The publisher's app calls
`POST /assignments/mine` to list its open links, with progress and partners, and
opens a link's map page in the app with that link's token.

When an account is taken off a link, or loses its role in the congregation, the
backend sends its open sessions a message on the `my-maps/*` realtime topic, so the
list reloads. `my-maps` is a topic, not a collection.

## Custom Routes

| Route | Caller | Purpose |
|-------|--------|---------|
| `GET /api/db-health` | Anyone | Database health check (`PRAGMA quick_check`) |
| `/auth/apple/callback` | Apple | Redirects Apple's form post to the front end |
| `/link/map` | Share link | The link's map, territory and settings |
| `/map/addresses` | Staff or share link | All addresses and options of a map |
| `/address/update`, `/address/add` | Staff or share link | Change or add an address |
| `/assignments/mine` | Any account | The caller's open links, congregations and groups |
| `/territory/link` | Staff | Quick link: makes a share link to the best next map |
| `/assistant/ask` | Staff, when the assistant is on | Answer a question or prepare a change |
| `/assistant/history`, `/assistant/feedback` | Staff | Past conversations; rate an answer |
| `/territory/reset`, `/territory/delete` | Administrator or conductor | Reset or delete a territory |
| `/assignment/assignees` | Administrator or conductor | Change which accounts an open link is given to |
| `/map/add`, `/map/reset`, `/map/territory/update` | Administrator | Create, reset, or move a map |
| `/map/codes`, `/map/code/add`, `/map/code/delete`, `/map/code/rename`, `/map/codes/update` | Administrator | Read, add, delete, rename and reorder address codes |
| `/map/floor/add`, `/map/floor/remove` | Administrator | Add or remove a floor (never the last one) |
| `/maps/sequence` | Administrator | Reorder the maps in a territory |
| `/options/update` | Administrator | Create, update and delete household options |
| `/user/search` | Administrator | Find accounts to add to the congregation, with emails masked |
| `/report/generate` | Administrator | Build the report now and email it to the caller |

**Quick link.** `/territory/link` skips finished maps (progress at or above the
congregation's `completion_threshold`, 90 by default) unless every map is
finished. It ranks the rest by fewest
active links, then distance from the caller, then work left, then lowest progress,
then map order. It returns a new link that expires after the congregation's
`expiry_hours`.

## Realtime

PocketBase pushes changes over Server-Sent Events (SSE). There are no WebSockets.

- **Subscribe checks.** `messages`, `addresses` and `address_options` are checked when a client subscribes. The filter must name a map the caller may see, and must not be able to match anything outside that scope. Anything in doubt is dropped.
- **Per-event checks.** Every scoped collection also has an `OnRecordEnrich` hook. So a connection stops receiving a map's rows once its link expires or its role is removed.
- **Channel names are never rewritten.** A subscription string is an SSE channel name. If the server rewrote it, events would go to a channel nobody listens on and vanish without an error. The hook may only keep or drop a subscription.
- **Share links on realtime.** Subscriptions do not inherit the publisher header, so the front end passes `link-id` in the subscription's `headers` option.
- **Client side.** `useRealtimeSubscription` (`src/hooks/useRealtime.ts`) retries with backoff and resubscribes when the tab regains focus. The address grid batches incoming events for 100 ms, so a map reset re-renders once.

A write's path decides whether realtime fires. Normal saves and deletes fire it. The
raw SQL delete in a territory delete deliberately does not, so publishers on those
maps are not flooded with events.

```typescript
useRealtimeSubscription(
  "addresses",
  handleSubscription,
  {
    filter: `map="${mapId}"`,
    fields: PB_FIELDS.ADDRESSES_SUBSCRIPTION,
    ...(assignmentId && { headers: { "link-id": assignmentId } })
  },
  [mapId, assignmentId],
  !!mapId,
  REALTIME_DEBOUNCE_MS
);
```

## Progress Tracking

Progress is not a cron job. When an address's `status` or `not_home_tries` changes,
an `OnRecordAfterUpdateSuccess("addresses")` hook recounts that map in the
background, then sums the territory from its maps' `aggregates`. A recount that
changes nothing skips the write.

A map or territory reset sets `bulk_reset:<mapID>` in the app store before its
transaction. The per-address hook skips while it is set, and the reset recounts once
at the end. So a 300-unit reset costs one recount, not 300.

Territories are also tracked in **rounds** for the S-13 record. A round starts when a
territory is created or reset. It completes when progress reaches the congregation's
`completion_threshold`, every counted map has been reset in the round, and some work
was done. Each start, map reset, completion and deletion is written to
`territories_log`.

## Background Jobs

Nine cron jobs run inside the backend. **All times are UTC.**

| Job | Cron (UTC) | Flag | What it does |
|-----|-----------|------|-------------|
| `cleanUpAssignments` | `1,6,11,…,56 * * * *` | `enable-assignments-cleanup` | Deletes expired share links and logs each one |
| `processMessages` | `8,38 * * * *` | `enable-message-processing` | Emails a digest of unread messages |
| `processInstructions` | `18,48 * * * *` | `enable-instruction-processing` | Emails a digest of pinned instructions |
| `processNotes` | `28 * * * *` | `enable-note-processing` | Emails a digest of changed address notes |
| `generateMonthlyReport` | `0 18 1 * *` | `enable-monthly-report` | Emails last month's Excel report to administrators |
| `processUnprovisionedUsers` | `0 18 * * *` | `enable-unprovisioned-user-processing` | Warns, then disables, accounts with no role |
| `processInactiveUsers` | `30 18 * * *` | `enable-inactive-user-processing` | Warns, then disables, inactive accounts |
| `processNewAddresses` | `0 19 * * *` | `enable-new-addresses-notification` | Emails the addresses added in the app in the last 24 hours |
| `cleanUpAssistantQuestions` | `30 19 * * *` | `enable-assistant-cleanup` | Deletes assistant conversations older than 90 days |

The daily jobs run between 18:00 and 19:30 UTC, which is 02:00 to 03:30 in
Singapore, outside morning field service.

Besides the jobs, hooks send two kinds of email right away: a notice when someone is
given a role, and a notice when a link is given to an account that turned link emails
on (`users.assignment_emails`).

### Flag Defaults

Backend flags are evaluated against one `environment` context, except the assistant
flag, which is evaluated per congregation.

| Flag | Without LaunchDarkly |
|------|---------------------|
| The 9 job flags | **On**, so a self-hosted server runs every job |
| `enable-report-ai-summary` | **Off** |
| `enable-admin-assistant` | **Off**, unless `ASSISTANT_ENABLED=true` |

## AI Features

Both features need `OPENAI_API_KEY`. Without it, or with the flag off, the app works
the same, minus the AI parts.

### Email Summaries

With `enable-report-ai-summary` on, report and digest emails open with a short
written summary.

| Email | Summary fields |
|-------|---------------|
| Monthly and on-demand reports | `coverage`, `needs_attention` |
| Message digest | `overview`, `todo` |
| Notes and instruction digests | `overview` |

- Model `gpt-5.6-terra` through Chat Completions, with a strict JSON schema and a 90-second timeout. All figures are counted in code first; the model only writes.
- The monthly report covers the previous calendar month. The on-demand report covers the last 30 days and goes only to the administrator who asked.
- If the call fails or the reply will not parse, the email goes out without the summary.
- **Privacy:** with summaries on, the text of messages and address notes is sent to OpenAI.

### Mapper Assistant

A chat panel in the staff shell (`enable-admin-assistant`, per congregation). Staff
ask questions about their congregation, or ask it to prepare changes.

- **Reads.** The model (`gpt-6.1-terra`, Responses API, streamed) only picks from a fixed set of query functions and their filters. Each function runs parameterised SQL. The congregation always comes from the caller's scope, never from the model.
- **Role limits.** A function above the caller's role is never offered to the model, and a call to one is refused.
- **Names hidden.** People's names reach the model only as tokens such as "Person QXWB". The backend puts the real names back before the answer is shown.
- **Changes.** The assistant never writes on its own. It returns a card, for example new maps, a quick link, a role change, an address status change or a group edit. When the admin confirms, the front end runs it with the admin's own session through the same calls the screens use (`src/utils/assistantActions.ts`), so every backend check applies again. Most cards offer **Undo**.
- **Files and photos.** The assistant accepts `.csv`, `.tsv`, `.txt` and `.json` files up to 300 KB, and photos. A photo goes to a separate reader call with no functions; the main model sees only the reader's text, with known names masked.
- **History.** Questions and answers (with names as tokens) are kept in `assistant_conversations` and `assistant_questions` for 90 days. Name-to-account pairings an admin confirmed are kept in `assistant_name_links`.
- **Rate limits.** 10 questions per minute per client, where rate limiting is on.

## Performance

- **Field projections everywhere.** Every list and subscribe call names its fields.
- **Hook-driven progress.** Recounts touch one map and sum the territory from map JSON. Bulk resets recount once.
- **Cached settings.** Quick-link settings are cached per congregation and cleared by a congregation update hook.
- **Code splitting.** Lazy routes and explicit Rolldown chunk groups, so React sits in its own long-lived chunk.
- **React Compiler.** Automatic memoisation; no hand-written `useMemo` or `useCallback`.
- **Virtualised lists** for long map and address lists.
- **SQLite tuning.** WAL mode, and transactions take the write lock at `BEGIN` (`_txlock=immediate`), so a write never fails because Litestream wrote first.

## Deployment

The hosted service runs on **Coolify**, with a `staging` and a `production`
environment. Cloudflare sits in front.

**Backend**

- Coolify builds the `Dockerfile`: branch `staging` for staging, `master` for production.
- The container serves port 8080. Its health check is `GET /api/db-health`.
- `/app/pb_data` holds the whole state and must be a persistent volume.
- Migrations run on every start (`serve`). They must be safe while the old container is still running, because the two overlap for about a minute.
- Litestream continuously copies `data.db` to Cloudflare R2. When `LITESTREAM_REPLICA_URL` is set and `data.db` is missing, the container restores it before PocketBase starts.

**Front end**

- A release on `master` runs semantic-release, then calls a Coolify webhook. Railpack builds `build/` and nginx serves it.
- Earlier builds' hashed `/assets/` files stay available for 30 days, so a phone on an older build can still load its lazy chunks.
- `index.html` and `sw.js` are never cached.

**Self-hosting.** Any Docker host works. See the [Self-Hosting Guide](self-hosting.md).

## Monitoring

- **Front end Sentry.** No performance tracing. Restrictive `dataCollection` (no user info, no request bodies, identifying headers denied). Hidden source maps are uploaded at build time.
- **Backend Sentry.** Errors and job panics, with traces sampled in production. PocketBase log rows are forwarded to Sentry with URLs scrubbed and IP addresses left out.
- **Audit logs.** `addresses_log`, `assignments_log`, `roles_log` and `territories_log`, all superuser-only.

## Limits

PocketBase runs only on SQLite. There are no read replicas, so the server scales up,
not out: more CPU, memory and faster disk on one instance. SQLite allows one writer
at a time, which is why bulk writes are batched and progress is recounted once per
operation.

## Next Steps

- [Data Models & Schema](data-models.md) - Collections and fields
- [Backend Setup](backend-setup.md) - Configure the backend
- [Frontend Setup](frontend-setup.md) - Deploy the frontend
