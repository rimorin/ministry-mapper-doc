# Data models

Ministry Mapper stores everything in SQLite through PocketBase. Almost every record
belongs to one congregation, and access checks start there.

The schema comes from one snapshot migration,
`migrations/1790062397_collections_snapshot.go`, plus the follow-up migrations listed
under [Migrations](#migrations).

| Kind | Collections |
|------|-------------|
| Core | `congregations`, `territories`, `maps`, `addresses`, `address_options`, `options`, `assignments`, `messages`, `roles`, `groups`, `users` (auth) |
| Notifications | `push_subscriptions` |
| Audit logs | `audit_log`, `addresses_log`, `assignments_log`, `roles_log`, `territories_log` |
| Assistant | `assistant_conversations`, `assistant_questions`, `assistant_name_links` |
| Analytics views | `analytics_maps`, `analytics_territories`, `analytics_not_home`, `analytics_user_audit` |
| PocketBase system | `_superusers`, `_mfas`, `_otps`, `_externalAuths`, `_authOrigins` |

## Entity relationships

![Entity relationships: congregations hold territories, maps, addresses and the other collections](assets/diagrams/data-model-light.svg#only-light)
![Entity relationships: congregations hold territories, maps, addresses and the other collections](assets/diagrams/data-model-dark.svg#only-dark)

Progress is not a separate collection. It lives in `maps.aggregates` (JSON) and in
the `progress` number on `maps` and `territories`.

## How access works

API rules stay basic and Go hooks do the scoping; see
[How checks work](architecture.md#how-checks-work). Below, **staff** means the
administrator, conductor and read_only roles. A `publisher` role never counts as staff.

| Collection | Read | Write |
|------------|------|-------|
| `congregations` | Staff of that congregation, or a link in it (view only; no list) | Update: administrator. Create and delete: superuser |
| `territories` | Staff (list must filter by `congregation`) | Administrator. Reset and delete through `/territory/*`: administrator or conductor |
| `maps` | Staff, or a link for that map (list must filter by `territory` or `congregation`) | Administrator; creation through `/map/add` |
| `addresses` | Staff, or a link for that map (list must filter by `map`) | Superuser only at the API. The app writes through `/address/*` and `/map/*` routes |
| `address_options` | Staff, or a link for that map | Superuser only at the API. Written by `/address/*`, `/map/*` and `/options/update` |
| `options` | Staff, or a link in that congregation | Superuser only at the API. Written by `/options/update` (administrator) |
| `assignments` | Staff of that congregation, the link's creator and assignees, or the link itself | Create and delete: administrator or conductor. No update rule; assignees change through `/assignment/assignees` |
| `messages` | Staff, or a link for that map (list only) | Create: staff or a link. Update (`read` and `pinned` only) and delete: administrator |
| `roles` | Your own rows, or the roster of a congregation where you are staff | Administrator |
| `groups` | Staff of that congregation | Administrator |
| `users` | Your own record, or accounts sharing a congregation with you (view only). Listing is superuser-only; administrators use `/user/search` | Create: public sign-up or OAuth2. Update: yourself. Delete: superuser |
| `push_subscriptions`, logs, assistant, analytics | Superuser only | Server only |

Most list rules also require a `fields` parameter.

## Core collections

### congregations

| Field | Type | Notes |
|-------|------|-------|
| `code` | text | Congregation code |
| `name` | text | |
| `expiry_hours` | number | How long a normal share link lasts, up to 24. Fractions allowed; zero or less means 24 |
| `max_tries` | number | "Not home" visits after which an address counts as done. Zero or less means no limit |
| `completion_threshold` | number | Integer 50–100. Progress at which a territory round counts as complete. Default 90 |
| `origin` | select | Country code: `us`, `cn`, `in`, `mx`, `eg`, `sa`, `bd`, `br`, `id`, `jp`, `kr`, `sg`, `my` |
| `timezone` | select | One of 20 IANA zones, from `America/New_York` to `Pacific/Auckland` |
| `notes_sent_until` | date | Hidden. How far the notes digest has reached; the next run starts there, at most a day back |

A change to `max_tries` recounts every map in the congregation. A change to
`max_tries` or `completion_threshold` rechecks every territory's round. Any update
clears the cached quick-link settings.

### territories

| Field | Type | Notes |
|-------|------|-------|
| `congregation` | relation | Cascade delete |
| `code` | text | |
| `description` | text | |
| `progress` | number | Integer 0–100, summed from the maps |
| `coordinates` | JSON | The boundary: an array of `{"lat", "lng"}` points, or `null` |
| `round_started_at` | date | Start of the current S-13 round. Set on create and on reset |
| `last_completed_at` | date | When the latest round completed |

A territory with fewer than 3 boundary points has no boundary. The map view lists
such territories separately so they can still be opened.

### maps

| Field | Type | Notes |
|-------|------|-------|
| `congregation` | relation | Cascade delete |
| `territory` | relation | Cascade delete |
| `sequence` | number | Integer. Order within the territory |
| `code` | text | |
| `description` | text | A plain string, or a JSON object of translations |
| `type` | select | `single` (houses) or `multi` (floors and units) |
| `coordinates` | JSON | `{"lat", "lng"}` or `null` |
| `aggregates` | JSON | Per-status counts, see below |
| `progress` | number | Percentage, 0–100 |
| `reset_at` | date | Last reset; decides whether the map counts as reset in the current round |

**`aggregates` is a contract.** Its keys are camelCase on purpose:

```json
{
  "notDone": 30,
  "done": 45,
  "notHome": 12,
  "invalid": 2,
  "dnc": 5,
  "completed": 53,
  "total": 87
}
```

`notHome` counts only not-home addresses still under `max_tries`. Territory progress
sums `$.completed` and `$.total` across maps, and `analytics_maps` reads the other
keys with `json_extract`. Renaming a key breaks both silently.

### addresses

| Field | Type | Notes |
|-------|------|-------|
| `congregation`, `territory`, `map` | relation | Copied down for fast queries; all cascade delete |
| `floor` | number | Floor number. Below floor 1, numbering skips 0 and goes to -1 |
| `code` | text | Unit code, required, pattern `^[a-zA-Z0-9-]+$` |
| `sequence` | number | Column order in the map grid, shared by every floor of the same code |
| `status` | select | `not_done`, `done`, `not_home`, `do_not_call`, `invalid` |
| `not_home_tries` | number | Not-home visit count |
| `notes` | text | |
| `last_notes_updated`, `last_notes_updated_by` | date, text | Set by a hook when `notes` changes |
| `dnc_time` | date | When marked do-not-call |
| `coordinates` | JSON | The unit's pin, `{"lat", "lng"}` or `null`. A pin exactly on its map's point counts as none |
| `source` | select | How it was made: `app`, `admin`, `map_init`, `floor_copy` |
| `created_by`, `updated_by` | text | Set by the server: the account's name, or the link's `publisher` name |

Household types are not a field here. They live in `address_options`.

**Hooks on update:**

- A notes change stamps `last_notes_updated` and `last_notes_updated_by`.
- A status change, or a `not_home_tries` change, writes an `addresses_log` row and recounts the map and its territory in the background.
- A notes-only edit does no recount.

### address_options

The link between an address and its household types.

| Field | Type | Notes |
|-------|------|-------|
| `address` | relation | Cascade delete |
| `map` | relation | Copied down for fast queries |
| `option` | relation | |
| `congregation` | relation | Copied down for fast queries |

Each `(address, option, map)` is unique. Every new address gets the congregation's
default option: map create, code add and floor add all do this.

### options

Household types, set per congregation.

| Field | Type | Notes |
|-------|------|-------|
| `congregation` | relation | Cascade delete |
| `code` | text | Short code, such as `RES` |
| `description` | text | Label |
| `is_countable` | bool | Counts towards progress |
| `is_default` | bool | Given to new addresses; one per congregation |
| `sequence` | number | Integer display order |

Only addresses with at least one countable option count towards progress. When an
option is deleted through `/options/update`, its addresses get the default option.

### assignments

A share link. The record id **is** the link token.

| Field | Type | Notes |
|-------|------|-------|
| `id` | text | 25 characters, `[a-zA-Z0-9]` |
| `congregation` | relation | Cascade delete |
| `map` | relation | Cascade delete. Must belong to the congregation |
| `user` | relation | The account that made the link. Set by the server |
| `assignees` | relation (up to 20) | Accounts the link is given to. Each must belong to the congregation |
| `publisher` | text | Name(s) shown on the link and used as the actor for its edits |
| `type` | select | `normal` or `personal` |
| `expiry_date` | date | Normal: from the congregation's `expiry_hours`. Personal: a date picked in the app. Refused at creation past 24 hours (normal) or 240 days (personal) |
| `accounts_only` | bool | Set when everyone named has an account. The link then opens only for its `assignees` and the congregation's staff |

- The server checks a link on every request: `id`, `map`, `expiry_date > now`, and for `accounts_only` the signed-in account.
- Assignees see their open links through `POST /assignments/mine`. Changing assignees after creation goes through `POST /assignment/assignees`.
- Deleting someone's role takes them off that congregation's links.
- `cleanUpAssignments` deletes expired links every 5 minutes. These deletes fire realtime events, so an open map page learns its link is gone.
- Giving a link to an account emails that account if it turned link emails on.

### messages

| Field | Type | Notes |
|-------|------|-------|
| `congregation` | relation | Cascade delete. Set by the server from the map |
| `map` | relation | Cascade delete |
| `message` | text | |
| `created_by` | text | Set by the server |
| `type` | select | `publisher`, `conductor` or `administrator`, set by the server from who sent it |
| `read` | bool | Set when an administrator opens the map's messages |
| `pinned` | bool | Pinned administrator instructions |
| `notified` | bool | Hidden. Set by `processMessages` once the message was emailed |

- A message sent through a link is always type `publisher`, unpinned and unread.
- Only `read` and `pinned` can change, and only an administrator's own message can be pinned.
- Pinned administrator messages are instructions. The map page shows them live in an **Instructions** banner; they are not emailed.
- Unread messages from publishers and conductors fill the administrators' inbox (`/messages/inbox`).

### roles

| Field | Type | Notes |
|-------|------|-------|
| `user` | relation | Required, cascade delete |
| `congregation` | relation | Required, cascade delete |
| `role` | select | `administrator`, `conductor`, `read_only`, `publisher` |
| `invited` | date | Set when the role came from an invitation. The role is removed after 14 days if the account is still not `verified` |

- Removing someone's access means deleting their row.
- `publisher` opens no congregation data. The account sees only links it was given.
- A change or delete that would leave a congregation without an enabled administrator is refused.
- A role row cannot be moved to another account or congregation.
- Every grant, change and revocation writes a `roles_log` row. A grant also emails the person.
- Deleting the last role of an account stamps `users.unprovisioned_since`, and removes the account from that congregation's links and groups.

### groups

Groups narrow the member picker to the people a conductor works with, such as a field
service group. **A group grants nothing.**

| Field | Type | Notes |
|-------|------|-------|
| `congregation` | relation | Required, cascade delete |
| `name` | text | Required, up to 50 characters, unique per congregation |
| `members` | relation (up to 1000) | Accounts; each must belong to the congregation |

### users

PocketBase auth collection.

| Field | Type | Notes |
|-------|------|-------|
| `email` | email | Sign-in identity. Saved lowercase; unique when not empty |
| `password` | password | Bcrypt, at least 6 characters |
| `verified` | bool | Email verified |
| `name` | text | Required, 2–50 characters, pattern `^[A-Za-z][\w\s\.\-']*$`. Extra spaces are trimmed |
| `disabled` | bool | A disabled account cannot sign in |
| `assignment_emails` | bool | Opt-in: email me when a link is given to me. Off by default |
| `last_login` | date | Set on every sign-in |
| `unprovisioned_since`, `unprovisioned_warning_sent_at`, `unprovisioned_final_warning_sent_at` | date | Used by the no-role account job |
| `inactive_warning_sent_at`, `inactive_final_warning_sent_at` | date | Used by the inactive account job. Cleared on sign-in |
| `admin_alerted_at` | date | When superusers were alerted about the account |

`last_login` and the lifecycle dates are hidden fields: only superusers and the
server can read or set them.

**Auth settings:**

- Password sign-in with `email` as the identity. An emailed code signs in on its own, or follows a password when MFA is on.
- OAuth2: Google and Apple, set up per environment. The provider's `name` maps to `name`. An OAuth2 email matches an existing account regardless of case.
- Auth rule `disabled = false`. Disabling an account also refreshes its token key, which cancels existing sessions.
- Sign-in lasts 30 days.
- New-location sign-in alerts are on.

### push_subscriptions

The phones each account turned notifications on for, written by `/push/*`.

| Field | Type | Notes |
|-------|------|-------|
| `user` | relation | Required, cascade delete |
| `endpoint` | text | Unique. An `https` address on a known push service (Apple, Google, Mozilla, Microsoft) |
| `p256dh`, `auth` | text | The phone's encryption keys |

An account keeps its 10 most recent phones. A phone saved again moves to the account
that saved it, and one its push service no longer knows is deleted at the next send.

## Audit logs

All five are superuser-only and written by the server. `audit_log` keeps plain text
ids, so a row outlives what it names. It never copies notes or message text, only
that they changed, and `cleanUpAuditLog` deletes its rows after a year.

In the other four, user relations come with an `*_email` copy, because accounts are
deleted automatically and a deleted account blanks every relation to it.
`changed_by` is empty when the actor is a superuser or a job, since they have no
`users` record.

| Collection | Written when | Main fields |
|------------|-------------|-------------|
| `audit_log` | A record is written through the API or the dashboard, a backend route changes data (status taps excepted), someone signs in (or fails to), resets a password or changes email, an account job acts, or a repair command runs with `--apply` | `action` (such as `map.reset`), `actor_type` (`user`, `superuser`, `link`, `anonymous` or `system`), `actor`, `actor_email`, `link`, `source` (`app`, `assistant` or `system`), `collection`, `record`, `congregation`, `summary`, `changes` (`[old, new]` per field); `ip` and `user_agent` for sign-ins |
| `addresses_log` | An address's status or not-home count changes | `address`, `congregation`, `territory` and `map` (plain text ids), `old_status`, `new_status`, `old_tries`, `new_tries`, `changed_by` (a name), `changed_by_user` and `link` (the account or link behind it), `source` (`assistant` when the assistant made it) |
| `assignments_log` | A link is made (`assigned`), deleted (`unassigned`), expires (`expired`) or its assignees change (`reassigned`) | `assignment`, `congregation`, `map`, `user`, `assignees`, `assignee_emails`, `publisher`, `type`, `expiry_date`, `action`, `changed_by` |
| `roles_log` | A role is `granted`, `changed` or `revoked` | `congregation`, `user`, `old_role`, `new_role`, `action`, `changed_by` |
| `territories_log` | A territory is `reset`, has a `map_reset`, is `completed` or `deleted` | `congregation`, `territory` and `territory_code` (text), `action`, `details` (JSON), `changed_by` |

## Assistant collections

Superuser-only; the assistant routes read and write them.

| Collection | Holds |
|------------|-------|
| `assistant_conversations` | One per conversation: `congregation`, `user`, `title` (up to 120 characters), `last_question` |
| `assistant_questions` | Each question: `question`, the `answer` with names as tokens, `tools` used, token counts, `rating` (-1, 0 or 1) and `reason`, `cards` (proposed changes and their outcome), `steps` (lookups and their rows, names included), `view` (the territory and map open), `status` |
| `assistant_name_links` | A name an admin typed, reduced to its words (`alias`), and the account they confirmed it means. One account per alias per congregation |

Deleting a conversation empties its questions but keeps them, so they still count
toward the daily limits. `cleanUpAssistantQuestions` deletes conversations 90 days
after their last question, and emptied questions 90 days after they were asked.

## Analytics views

Four read-only SQL views, superuser-only. They hold no rows of their own and feed the
monthly report.

| View | What it shows |
|------|---------------|
| `analytics_maps` | Each map with its `aggregates` flattened into `done`, `not_done`, `not_home`, `dnc`, `invalid` columns, and its coordinates as `lat` and `lng` |
| `analytics_territories` | Each territory with its congregation name, address count and a count per status |
| `analytics_not_home` | Every not-home address, marked `maxed_out` or `retrying` against `max_tries` |
| `analytics_user_audit` | Each account with `last_login`, days inactive, disabled and verified flags, role count and its congregations |

## Business rules

### Progress

Only addresses with at least one countable option count. `do_not_call` and `invalid`
addresses leave the count entirely.

```
total     = done + not_done + not_home_at_limit + not_home_under_limit
completed = done + not_home_at_limit
progress  = round(completed / total * 100)
```

- `not_home_at_limit` means `not_home_tries >= max_tries`. These count as completed.
- When `max_tries` is zero or less, no not-home address ever counts as completed.
- Rounding is to the nearest whole number, so 199 of 200 shows 100%.

Territory progress comes from the maps, never from a fresh address scan:

```
territory.progress = round(SUM(maps.aggregates.completed) / SUM(maps.aggregates.total) * 100)
```

A map with no countable addresses adds 0 of 0 and does not pull the figure down.
A hook recounts as writes land; see [Progress tracking](architecture.md#progress-tracking).

### Resets

A map or territory reset sets `done` and `not_home` addresses back to `not_done`.
`do_not_call` and `invalid` stay as they are.

### Territory rounds (S-13)

A round starts when a territory is created or reset, or when a map is reset after the
previous round completed. It completes once all of these hold:

- territory progress is at or above `completion_threshold`;
- every map with countable addresses was reset in this round, or created after it started;
- some address was worked since the round started.

The completion is dated by the last work in the round. Each event goes to
`territories_log`.

### Sequences

Two unrelated fields share the name:

| Field | Scope | Meaning |
|-------|-------|---------|
| `addresses.sequence` | Per map | Column order of the grid; one value per `code`, shared across floors |
| `maps.sequence` | Per territory | Order of maps in the territory list |

- New codes get the current highest sequence plus one.
- `/maps/sequence` needs every map id in the territory and renumbers them 1 to N.
- `/map/codes/update` needs a complete, duplicate-free order.
- Gaps are fine; collisions are not. Two codes with the same sequence put one unit under its neighbour's column, and the Excel report drops one of them.

The [`fix-sequences` command](backend-setup.md#console-commands) repairs old
collisions. It writes with raw SQL, so it fires no realtime events and does not
change `updated` or `updated_by`. Each repaired map gets an `audit_log` row.

### Floors and codes

- Adding a floor copies the codes of the current top or bottom floor.
- Removing the last floor, or deleting the last code, is refused.

## Relationships and cascades

| Relationship | On delete |
|--------------|-----------|
| Congregation → territories, maps, addresses, options, roles, groups, assignments, messages | Cascade |
| Territory → maps, addresses | Cascade |
| Map → addresses, assignments, messages | Cascade |
| Address → address_options | Cascade |
| User → roles, push_subscriptions | Cascade |
| User → assignments (`user`, `assignees`) | No cascade; the link stays |
| Option → address_options | No cascade; `/options/update` moves addresses to the default option |
| Any record → audit logs | No cascade; log rows stay |

## Indexes

| Collection | Indexes |
|------------|---------|
| `users` | `email` (unique, non-empty only), `tokenKey` (unique) |
| `territories` | `(congregation, code)` |
| `maps` | `(territory, code)`, `(territory, sequence)`, `(congregation)` |
| `addresses` | `(code, map)`, `(floor, map)`, `(map, status)`, `(territory, status)`, `(source, created)` |
| `address_options` | `(address, option, map)` unique, `(map)`, `(option)` |
| `options` | `(congregation, sequence)`, `(congregation, is_default)` |
| `assignments` | `(expiry_date)`, `(user, created)`, `(map, expiry_date)` |
| `messages` | `(map, pinned, created)`, `(map, type, pinned)`, `(map, type, read)` |
| `roles` | `(congregation, role)`, `(user, congregation, role)` |
| `groups` | `(congregation, name)` unique |
| `push_subscriptions` | `(endpoint)` unique, `(user)` |
| `audit_log` | `(created)`, `(congregation, created)` |
| `addresses_log` | `(territory, created)`, `(map, created)`, `(congregation, created)`, `(address)` |
| `assignments_log` | `(map, created)`, `(user, created)` |
| `roles_log` | `(congregation, created)`, `(user, created)` |
| `territories_log` | `(territory, created)`, `(congregation, created)` |
| `assistant_conversations` | `(congregation, user, last_question)` |
| `assistant_questions` | `(congregation, created)`, `(conversation, created)` |
| `assistant_name_links` | `(congregation, alias)` unique |

`congregations` has none; it is always read by id.

## Migrations

`serve` applies pending migrations on every start, in every environment. Automigrate,
which writes migration files from dashboard edits, runs only under `go run`.

PocketBase runs migrations in filename order, and digits sort before letters, so the
`initial_*.go` files run **after** the numbered ones.

| Migration | What it does |
|-----------|-------------|
| `1790062397_collections_snapshot.go` | The base schema: 23 collections, imported with `deleteMissing` |
| `1790200000_basic_territory_view_rule.go` | Territory view rule back to "signed in"; scope moved to hooks |
| `1790663116_roles_require_user_congregation.go` | Deletes roles missing a user or congregation, then makes both required |
| `1791882773_territory_rounds.go` | Adds `territories_log`, the round fields and `completion_threshold`; backfills completed territories |
| `1793580309_addresses_log_tries.go` | Adds `old_tries` and `new_tries` to `addresses_log` |
| `1793628820_log_user_emails.go` | Adds `*_email` copies to the audit logs |
| `1793976436` to `1793976439` | Assistant question log, conversations, rate limits, the `disabled = false` auth rule, and stored answer detail |
| `1794799632_publisher_role.go` | Adds the `publisher` role and `assignments.assignees` |
| `1794900000`, `1795300000` | Link email setting, ending as the opt-in `users.assignment_emails` |
| `1795000000_assistant_name_links.go` | Adds `assistant_name_links` |
| `1795100000_users_sign_in_length.go` | Sign-in length 30 days (keeps a longer value set in the dashboard) |
| `1795200000_push_subscriptions.go` | Adds `push_subscriptions` and the `/push/` rate limit |
| `1795400000_groups.go` | Adds `groups` |
| `1796100000` to `1796400000` | Rate limit for `/user/search`, trimmed names, a superuser-only users list, and hidden `last_login` and lifecycle dates |
| `1796500000_message_notified.go` | Adds `messages.notified`; marks messages over an hour old as notified, so the first digest carries no backlog |
| `1796700000_cascade_lookup_indexes.go` | Indexes `addresses_log.address` and `address_options.option`, which map and household type deletes look up |
| `1796800000_notes_sent_until.go` | Adds `congregations.notes_sent_until` for the notes digest |
| `1796900000_drop_analytics_daily_status.go` | Drops the unused `analytics_daily_status` view |
| `1797000000_assistant_cards_size.go` | Raises the size limit of `assistant_questions.cards` to 2 MB, for file imports |
| `1797100000_link_accounts_only.go` | Adds `assignments.accounts_only` |
| `1797200000`, `1797200100` | Adds `audit_log`, and `changed_by_user`, `link` and `source` to `addresses_log` |
| `1797300000_member_invites.go` | Adds `roles.invited`, sets 6-digit codes that last 10 minutes and sign in alone, and limits `/user/invite` |
| `initial_admin_usr.go` | Creates the first superuser from `PB_ADMIN_EMAIL` and `PB_ADMIN_PASSWORD`, when both are set |
| `initial_google_oauth.go` | Adds Google OAuth2 when `GOOGLE_CLIENT_ID` and `GOOGLE_CLIENT_SECRET` are set |
| `initial_origins.go` | Adds `origin` and `timezone` if missing |
| `initial_settings.go` | App name and URL, SMTP, batch API and rate-limit rules from the environment |
| `initial_user_auth.go` | Sets OTP and MFA from `PB_OTP_ENABLED` and `PB_MFA_ENABLED` |

Test seed data lives in `initial_test_data.go`, behind the `testdata` build tag, so it
never reaches a production build.

Environment variables read inside a migration take effect on the **first** run
against a database only. Changing them later does nothing; change the setting in the
PocketBase dashboard instead.

## Next steps

- [Architecture](architecture.md) - How the parts fit together
- [Backend Setup](backend-setup.md) - Configure the backend
