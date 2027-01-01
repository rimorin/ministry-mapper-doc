# Architecture

Ministry Mapper has two parts:

- **Front end** — a React app, built to static files and installable as a PWA. Repository: `ministry-mapper-v2`.
- **Backend** — a Go program built on PocketBase, with an embedded SQLite database. Repository: `ministry-mapper-be`.

## System diagram

![System diagram: the browser talks to the backend container, which keeps data in SQLite, backs it up to Cloudflare R2 and calls outside services](assets/diagrams/system-light.svg#only-light)
![System diagram: the browser talks to the backend container, which keeps data in SQLite, backs it up to Cloudflare R2 and calls outside services](assets/diagrams/system-dark.svg#only-dark)

Every custom route is a `POST` with a JSON body. Plain collection reads and writes use
PocketBase's own REST API at `/api/collections/{collection}/records`.

## Technology stack

### Backend

| Layer | Technology | Notes |
|-------|-----------|-------|
| Language | Go | |
| Framework | PocketBase | Auth, CRUD, realtime, admin UI and migrations |
| Database driver | `modernc.org/sqlite` | Pure Go, so the image builds with `CGO_ENABLED=0` |
| Query builder | `pocketbase/dbx` | Raw SQL for aggregates and access checks |
| Validation | ozzo-validation | |
| CLI | Cobra | `serve`, `fix-sequences` and `vapid-keys` |
| Error tracking | sentry-go | |
| Email | mailersend-go | Digests, reports and notices |
| Web push | Go standard library (`internal/push`) | No push library |
| Feature flags | LaunchDarkly go-server-sdk | |
| Reports | Excelize | Excel workbooks |
| AI | openai-go | The message digest summary and the Mapper Assistant |
| Container | Docker, Go on Alpine | Includes the Litestream binary for restores |

### Front end

| Layer | Technology | Notes |
|-------|-----------|-------|
| Runtime | Node.js | Build toolchain only |
| UI library | React | With the React Compiler |
| Language | TypeScript | `strict` mode |
| Build tool | Vite | Rolldown-based |
| Routing | wouter | |
| State | React hooks and narrow contexts | No state library |
| Styling | Tailwind CSS | Theme tokens in `src/index.css`; no `tailwind.config` |
| Components | shadcn/ui on Base UI (`@base-ui/react`) | Style `base-vega`; no Radix, no Bootstrap |
| Icons | lucide-react | |
| Animation | motion | |
| Modals | NiceModal (`@ebay/nice-modal-react`) | |
| Forms | react-hook-form | No schema library |
| Maps | Leaflet + react-leaflet | |
| Long lists | react-window | |
| Drag and drop | @dnd-kit | Reordering options and maps |
| Translation | i18next + react-i18next | en, es, id, ja, ko, ms, ta, zh |
| Offline storage | idb (IndexedDB) | Address cache and offline write queue |
| Backend SDK | PocketBase JS SDK | |
| Feature flags | launchdarkly-react-client-sdk | |
| Error tracking | @sentry/react | |
| PWA | vite-plugin-pwa | `generateSW`, auto-update; imports `public/push-sw.js` |
| Tests | Vitest | jsdom |
| Lint and format | Oxlint / Oxfmt | No ESLint or Prettier |

## External services

| Service | Used by | Purpose |
|---------|---------|---------|
| **LaunchDarkly** | Both | Backend: one flag per cron job, `enable-report-ai-summary` and `enable-admin-assistant`. Front end: `enable-publisher-role`, `enable-member-invite`, `enable-admin-assistant` and a maintenance-mode flag |
| **OpenAI** | Backend | The Mapper Assistant and an optional summary in the message digest. Needs `OPENAI_API_KEY` |
| **MailerSend** | Backend | Digests, reports, invitations, role notices and link notices |
| **SMTP** | Backend | PocketBase's own email: verification, password reset, OTP codes |
| **Sentry** | Both | Errors. Projects `ministry-mapper-fe` and `ministry-mapper-be` |
| **Umami** | Front end | Self-hosted, privacy-friendly analytics. Off unless `VITE_UMAMI_SRC_URL` and `VITE_UMAMI_WEBSITE_ID` are both set |
| **Geoapify** | Front end | Map tiles (`osm-carto`), address autocomplete, and walking or driving routes. One key: `VITE_GEOAPIFY_API_KEY` |
| **Google, Apple** | Backend | OAuth2 sign-in, configured per environment in the PocketBase dashboard |
| **Web push services** | Backend | Apple, Google, Mozilla and Microsoft deliver map notifications to phones. Needs `VAPID_PRIVATE_KEY` |
| **Cloudflare** | Hosting | DNS and CDN; R2 stores the Litestream database backups |

## Data model

Almost every record belongs to one congregation, and access checks start there. See
[Data Models & Schema](data-models.md) for each collection and its fields.

## Front end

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

### Code layout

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

### State and data flow

There is no state library. State lives in page-level containers. Logic sits in hooks
that receive setters. Contexts are small and purpose-built. Preferences and saved
copies go to `localStorage`; address data and queued edits go to IndexedDB.

A user action flows like this: a component calls a hook; the hook calls a helper in
`src/utils/pocketbase.ts`; the backend checks access, saves, and runs its hooks; the
change comes back to every open client over realtime.

Two rules keep requests cheap and correct:

- Server logic is called through `callFunction(path, {method, body})`, which posts to a custom route.
- Every list or subscribe call names its `fields` and a `requestKey`. Reads and updates retry on transient errors through `withRetry`.

### Offline use (SmartSync)

Address changes from the map page and the staff shell do not go straight to the
server. They go into an IndexedDB queue first (`src/utils/smartsync.ts`, database
`ministry-mapper-smartsync`). So a publisher in a lift lobby with no signal can keep
working.

- The queue (`pending-ops`) is flushed when the device is online. Each queued change is one request to `/address/update` or `/address/add`, which saves the address and its household options together.
- Failed sends retry with exponential backoff (15 seconds up to 5 minutes, with jitter). A change that fails 3 times is dropped. A `401` stops the flush and keeps the queue.
- A change that was mid-send when the app closed is retried on the next start.

The app also keeps saved copies, so a map reopens without signal:

| Where | Key | Holds |
|-------|-----|-------|
| IndexedDB | `address-cache` store | A map's addresses, for 7 days |
| `localStorage` | `mm-assignment-<linkId>` | A link's map, territory and settings, for 7 days |
| `localStorage` | `mm-assignment-<linkId>-messages` | A link's messages and instructions |
| `localStorage` | `mm-my-links` | The account's **My Maps** list, with its account id |
| `localStorage` | `mm-publisher-account` | Marks a publisher-only account, so a failed role load opens **My Maps** |

A share link shows its saved copy when `/link/map` fails or takes over 5 seconds. The
live answer replaces it when it arrives. A link's saved copies are deleted when the
link ends; sign-out removes the **My Maps** keys.

### App updates

The service worker (`vite-plugin-pwa`, `generateSW`) takes over open pages as soon
as a new build is deployed. The new build then loads at a natural break
(`src/utils/appUpdate.ts`):

- when the user taps **Reload** on the update toast;
- when the user returns after 30 minutes or more away;
- on the next screen change, such as opening another address or switching map view.

Automatic reloads wait while the device is offline, a dialog is open, or a text field
has focus. An optional `minVersion` in `package.json` is published in `version.json`;
a client older than it drops its cached app and reloads at once.

### Feature flags in the browser

LaunchDarkly must not delay the first paint. `src/lib/launchdarkly.ts` waits a short
time for flags, then renders with all flags off. A signed-in account is a `user`
context keyed by its id, with its roles, congregation and group names. Signed-out
visitors, share-link visitors included, share one `anonymous` key.

## Authentication

| Method | How it works |
|--------|-------------|
| Email and password | PocketBase password auth on the `users` collection |
| Email OTP | A 6-digit code, valid for 10 minutes, that signs in on its own. Used alone, it allows 5 tries per account every 10 minutes, from all addresses together. Only when `PB_OTP_ENABLED` is `true` on first setup |
| MFA | The emailed code as a second step after a password. Only when `PB_MFA_ENABLED` is `true` on first setup. No authenticator apps, no backup codes |
| Google OAuth2 | Full-page redirect to Google, back to `/auth/callback` |
| Apple OAuth2 | Apple posts its reply to the backend's `/auth/apple/callback`, which redirects to `/auth/callback`. The button shows only when the backend offers Apple |
| Share link | The link token travels in the `link-id` header. No account, unless the link is [kept to accounts](#publishers-and-my-maps) |

- OAuth2 uses the front end's own `startOAuth2Flow` / `completeOAuth2Flow` instead of the SDK's `authWithOAuth2`. The SDK waits for the code on a realtime connection, and iOS drops that connection when a Home Screen app is suspended behind the provider's sign-in page.
- A disabled account cannot sign in (`users` auth rule `disabled = false`). Disabling an account also cancels its existing tokens.

## Access control

### Roles

An account's role in a congregation is a row in `roles`.

| Who | What they can do |
|-----|-----------------|
| **administrator** | Everything: maps, floors, codes, territories, congregation settings, household options, roles, groups, reports, account search |
| **conductor** | All read access, plus share links and quick links, changing who a link is given to, and resetting or deleting territories |
| **read_only** | Read the congregation's territories, maps, addresses and messages; make quick links |
| **publisher** | No congregation data. Sees only the links given to the account, under **My Maps** |
| **Share-link holder** | Read and update the addresses of one map until the link expires. No account needed, unless the link is kept to accounts |

Administrator, conductor and read_only are the **staff** roles. A publisher has a
role row but is never treated as staff. Any staff role, or a valid link for the map,
may update and add addresses.

The front end shows the publisher role, the member picker, **My Maps** and the
**People** screen only when the per-congregation `enable-publisher-role` flag is on.
The backend does not check this flag.

Inviting by email is shown only when the per-congregation `enable-member-invite`
flag is on. The backend does not check that one either.

### How checks work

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
`POST /assignments/mine` to list its open links, with progress, partners and each
map's location, and opens a link's map page in the app with that link's token.

When everyone named on a new link has an account, the front end sets
`accounts_only`. That link opens only for its assignees and the congregation's
staff, so a forwarded copy opens nothing. `/link/map` answers `403` "Accounts only",
and the map page asks the visitor to sign in.

When an account is taken off a link, or loses its role in the congregation, the
backend sends its open sessions a message on the `my-maps/*` realtime topic, so the
list reloads.

## Custom routes

| Route | Caller | Purpose |
|-------|--------|---------|
| `/auth/apple/callback` | Apple | Redirects Apple's form post to the front end |
| `/link/map` | Share link | The link's map, territory and settings |
| `/map/addresses` | Staff or share link | All addresses and options of a map |
| `/address/update`, `/address/add` | Staff or share link | Change or add an address |
| `/assignments/mine` | Any account | The caller's open links, congregations and groups |
| `/push/key`, `/push/subscribe`, `/push/unsubscribe` | Any account | The public push key; save or remove this phone for notifications |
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
| `/messages/inbox` | Administrator | Maps with unread messages from publishers and conductors, newest first, each with its latest one |
| `/user/search` | Administrator | Find accounts to add to the congregation, with emails masked |
| `/user/invite` | Administrator | Add someone by email, creating the account if needed, or email an invitation again. At most 20 an hour per administrator |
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
- **Custom topics.** `my-maps/*` and `message-inbox/*` are topics, not collections. The backend sends them only a nudge, and the app reloads from a route. An administrator's inbox is nudged when an unread message from a publisher or conductor arrives, is read or is deleted.
- **Client side.** `useRealtimeSubscription` (`src/hooks/useRealtime.ts`) retries a failed subscribe with backoff. Subscriptions stay open while the tab is hidden; lists reload on reconnect or tab return to catch up. The address grid batches incoming events for 100 ms, so a map reset re-renders once.

A write's path decides whether realtime fires. Normal saves and deletes fire it. The
raw SQL delete in a territory delete deliberately does not, so publishers on those
maps are not flooded with events.

## Progress tracking

Progress is not a cron job. When an address's `status` or `not_home_tries` changes,
an `OnRecordAfterUpdateSuccess("addresses")` hook recounts that map in the
background, then sums the territory from its maps' `aggregates`. A recount that
changes nothing skips the write.

A map or territory reset sets `bulk_reset:<mapID>` in the app store before its
transaction. The per-address hook skips while it is set, and the reset recounts once
at the end. So a 300-unit reset costs one recount, not 300.

Territories are also tracked in **rounds** for the S-13 record; see
[Territory rounds](data-models.md#territory-rounds-s-13).

## Background jobs

Cron jobs run inside the backend. **All times are UTC.**

| Job | Cron (UTC) | Flag | What it does |
|-----|-----------|------|-------------|
| `cleanUpAssignments` | `1,6,11,…,56 * * * *` | `enable-assignments-cleanup` | Deletes expired share links and logs each one |
| `processMessages` | `8,38 * * * *` | `enable-message-processing` | Emails administrators the unread messages from publishers and conductors not yet sent, then marks them `notified` |
| `processNotes` | `28 * * * *` | `enable-note-processing` | Emails a digest of changed address notes |
| `generateMonthlyReport` | `0 18 1 * *` | `enable-monthly-report` | Emails last month's Excel report to administrators |
| `processUnprovisionedUsers` | `0 18 * * *` | `enable-unprovisioned-user-processing` | Warns, then disables, accounts with no role. Deletes an account whose invitation ended |
| `processInactiveUsers` | `30 18 * * *` | `enable-inactive-user-processing` | Warns, then disables, inactive accounts |
| `expireInvites` | `45 18 * * *` | `enable-invite-expiry` | Removes roles given by invitation when nobody signed in within 14 days |
| `processNewAddresses` | `0 19 * * *` | `enable-new-addresses-notification` | Emails the addresses added in the app in the last 24 hours |
| `cleanUpAssistantQuestions` | `30 19 * * *` | `enable-assistant-cleanup` | Deletes assistant conversations older than 90 days |
| `cleanUpAuditLog` | `45 19 * * *` | `enable-audit-cleanup` | Deletes `audit_log` rows older than a year |
| `checkDatabaseIntegrity` | `15 20 * * *` | `enable-db-integrity-check` | Runs `PRAGMA quick_check` on `data.db` and reports damage to Sentry |
| `pingRealtimeClients` | `* * * * *` | `enable-realtime-ping` | Pings each open realtime connection, so Cloudflare does not drop it as idle |

The daily jobs run between 18:00 and 20:15 UTC, which is 02:00 to 04:15 in
Singapore, outside morning field service.

Besides the jobs, hooks send notices right away: an email when someone is given a
role, and a push and an optional email when a link is given to an account (see
[Push notifications](#push-notifications)).

### Flag defaults

Backend flags are evaluated against one `environment` context, except the assistant
flag, which is evaluated per congregation.

| Flag | Without LaunchDarkly |
|------|---------------------|
| Every job flag | **On**, so a self-hosted server runs every job |
| `enable-report-ai-summary` | **Off** |
| `enable-admin-assistant` | **Off**, unless `ASSISTANT_ENABLED=true` |

### Report and notes emails

These emails use no AI. Code writes every line from counted figures.

- **Report.** The monthly report covers the previous calendar month; the on-demand report covers the last 30 days and goes only to the administrator who asked. Months follow the congregation's time zone.
- **What it shows.** Four figures (visits, homes reached, nobody home, do not call), a short summary, the territories waiting longest, and up to five items that need a decision. The Excel workbook is attached.
- **How it counts.** Maps are recounted first. Figures come from `addresses_log`; a home counts once, and a change undone within 10 minutes is left out. Finished territories come from `territories_log`.
- **Held figures.** If the log does not match the homes' current statuses, the email leaves out its figures, still attaches the workbook, and reports to Sentry.
- **Notes.** Notes changed since the congregation's last notes email (`notes_sent_until`, at most a day back), word for word, grouped by map in unit order. A failed send is retried on the next run.

## Push notifications

When a link is given to an account, the backend pushes a notice to each phone that
account turned notifications on for. The account that made the link and disabled
accounts are skipped. The notice names the map, when the link ends and any partners;
tapping it opens the map page. An email follows only if the account turned link
emails on (`users.assignment_emails`).

- **Sender.** `internal/push` encrypts each message for the phone (RFC 8291) and signs the request with the server's VAPID key (RFC 8292). It sends no `Topic` header, because Apple refuses one. A busy or unreachable push service gets one retry; a push that still fails is reported to Sentry. A phone its push service no longer knows is removed.
- **Keys.** `VAPID_PRIVATE_KEY` turns notifications on; `./main vapid-keys` prints a new one. The public key is derived from it and served by `/push/key`. Without it, the app offers no notifications.
- **Phones.** `/push/subscribe` and `/push/unsubscribe` keep `push_subscriptions`, up to 10 phones per account.
- **Display.** The payload uses the declarative web push format. Safari and Firefox show it themselves; Chrome hands it to `public/push-sw.js`, which the service worker imports.
- **Shared phones.** Sign-out cancels the phone's subscription first. Signing in as another account cancels one an earlier account left behind.

## AI Features

Both features need `OPENAI_API_KEY`. Without it, or with the flag off, the app works
the same, minus the AI parts.

### Message digest summary

With `enable-report-ai-summary` on, the message digest opens with a short overview
and a to-do list (`overview`, `todo`).

- Model `gpt-5.6-terra` through Chat Completions, with a strict JSON schema and a 90-second timeout.
- If the call fails or the reply will not parse, the email goes out without the summary.
- **Privacy:** with the summary on, the text of unread messages is sent to OpenAI.

### Mapper Assistant

A chat panel in the staff shell (`enable-admin-assistant`, per congregation). Staff
ask questions about their congregation, or ask it to prepare changes.

- **Reads.** The model (`gpt-6.1-terra`, Responses API, streamed) only picks from a fixed set of query functions and their filters. Each function runs parameterised SQL. The congregation always comes from the caller's scope, never from the model.
- **Role limits.** A function above the caller's role is never offered to the model, and a call to one is refused.
- **Names hidden.** People's names reach the model only as tokens such as "Person QXWB". The backend puts the real names back before the answer is shown.
- **Changes.** The assistant never writes on its own. It returns a card, for example new maps, a quick link, a role change, an address status change or a group edit. When the admin confirms, the front end runs it with the admin's own session through the same calls the screens use (`src/utils/assistantActions.ts`), so every backend check applies again. Those calls send `X-Source: assistant`, so the audit log marks them. Most cards offer **Undo**.
- **Files and photos.** A question carries up to 10 photos (JPEG, PNG or WebP), or one `.csv`, `.tsv`, `.txt` or `.json` file up to 2 MB. Each photo goes to a separate reader call with no functions; the main model sees only the reader's text, with known names masked. A file can set up a whole congregation as up to 40 new-map cards, confirmed together.
- **History.** Questions and answers (with names as tokens) are kept in `assistant_conversations` and `assistant_questions` for 90 days. Deleting a conversation empties its questions but keeps them until then, so they still count toward the daily limits. Name-to-account pairings an admin confirmed are kept in `assistant_name_links`.
- **Limits.** 300 questions per congregation and 100 per person in any 24 hours; each photo or file counts as one more. Two questions at a time per person, and 10 requests per minute per client where rate limiting is on.

## Performance

- **Cached settings.** Quick-link settings are cached per congregation and cleared by a congregation update hook.
- **Code splitting.** Lazy routes and explicit Rolldown chunk groups, so React sits in its own long-lived chunk.
- **Virtualised lists** for long map and address lists.
- **SQLite tuning.** WAL mode, and transactions take the write lock at `BEGIN` (`_txlock=immediate`), so a write never fails because Litestream wrote first.

## Deployment

The hosted service runs on **Coolify**, with a `staging` and a `production`
environment. Cloudflare sits in front.

**Backend**

- Coolify builds the `Dockerfile`: branch `staging` for staging, `master` for production.
- The container serves port 8080. Its health check is PocketBase's `GET /api/health`.
- `/app/pb_data` holds the whole state and must be a persistent volume.
- Migrations run on every start (`serve`). They must be safe while the old container is still running, because the two overlap for about a minute.
- Litestream continuously copies `data.db` to Cloudflare R2. When `LITESTREAM_REPLICA_URL` is set and `data.db` is missing, the container restores it before PocketBase starts.

**Front end**

- A release on `master` runs semantic-release, then calls a Coolify webhook. Railpack builds `build/` and nginx serves it.
- Earlier builds' hashed `/assets/` files stay available for 30 days, so a phone on an older build can still load its lazy chunks.
- `index.html` and `sw.js` are never cached.

**Self-hosting.** Any Docker host works. See the [Self-hosting guide](self-hosting.md).

## Monitoring

- **Front end Sentry.** No performance tracing. Restrictive `dataCollection` (no user info, no request bodies, identifying headers denied). Hidden source maps are uploaded at build time.
- **Backend Sentry.** Errors and job panics, with traces sampled in production. PocketBase log rows are forwarded to Sentry with IP addresses left out, and URLs without their query or share-link id.
- **Database integrity.** `checkDatabaseIntegrity` reads the whole database daily. Litestream backups reach back only 7 days, so damage must surface while a clean backup still exists.
- **Audit logs.** `audit_log` records who changed what: record writes (dashboard included), write routes, sign-ins and refused sign-ins, account jobs and repair commands. `addresses_log`, `assignments_log`, `roles_log` and `territories_log` keep each area's history. All are superuser-only; see [Audit logs](data-models.md#audit-logs).

## Next steps

- [Data Models & Schema](data-models.md) - Collections and fields
- [Backend Setup](backend-setup.md) - Configure the backend
- [Frontend Setup](frontend-setup.md) - Deploy the frontend
