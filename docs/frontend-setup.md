# Frontend Setup Guide

!!! warning "Self-Hosting Not Recommended"
    This guide is for advanced users who want to self-host Ministry Mapper. We don't encourage self-hosting because of the technical work, upkeep and security duties involved.

    **Most users should** use the hosted service at **[ministry-mapper.com](https://ministry-mapper.com)**.

!!! info "Looking for User Documentation?"
    If you want to learn how to use Ministry Mapper, see [Getting Started](getting-started.md) or the [User Guide](user-guide.md) instead.

## Overview

The frontend ([ministry-mapper-v2](https://github.com/rimorin/ministry-mapper-v2)) is a React single-page app. It talks to a PocketBase backend ([ministry-mapper-be](https://github.com/rimorin/ministry-mapper-be)) and builds to a folder of static files you can serve from any web server.

For the full self-hosting walkthrough, see the [Self-Hosting Guide](self-hosting.md).

## Technology Stack

- **Node.js >= 24.15.0** (`engines.node` in `package.json`). CI builds with Node 26.
- **React 19**, compiled with the **React Compiler** in both the build and the tests
- **TypeScript 7** in strict mode, with the path alias `@/*` for `src/*`
- **Vite 8** (Rolldown-based) for the dev server and build
- **Tailwind CSS 4**, configured in CSS. There is no `tailwind.config` file; theme tokens live in `src/index.css`
- **shadcn/ui on Base UI** (not Radix) with lucide icons
- **Wouter** for routing
- **PocketBase JS SDK** for the backend connection and realtime updates
- **i18next** for the 8 languages
- **Leaflet** and react-leaflet for maps, with tiles from Geoapify
- **React Hook Form** without a schema library (Zod is not used)
- **vite-plugin-pwa** for the service worker
- **Vitest** for tests, **Oxlint** for linting and **Oxfmt** for formatting (there is no ESLint or Prettier)
- Optional services: **LaunchDarkly** (feature flags), **Sentry** (errors), **Umami** (analytics)

## Local Development

### 1. Clone and install

```bash
git clone https://github.com/rimorin/ministry-mapper-v2.git
cd ministry-mapper-v2
npm install
```

`npm install` also sets up the Husky git hooks.

### 2. Create your `.env`

```bash
cp .env.example .env
```

At minimum, set `VITE_POCKETBASE_URL` (for example `http://localhost:8090`) and `VITE_GEOAPIFY_API_KEY`. See [Environment Variables](#environment-variables) for the full list.

!!! note "`.env.example` vs `.env.sample`"
    The frontend template is **`.env.example`**. The backend repository uses **`.env.sample`**.

You also need a running backend. See the [Backend Setup Guide](backend-setup.md).

### 3. Start the dev server

```bash
npm start
```

The app opens at `http://localhost:3000`. If port 3000 is taken, Vite picks the next free port.

`npm start` and `npm run build` first run `scripts/prebuild.js`, which writes two gitignored files:

- `public/changelog.json`: the in-app "What's New" notes, built from `release-notes/` in every language and capped at the 10 latest releases
- `public/version.json`: the current version, used by the update check (see [App Updates](#app-updates))

### npm scripts

| Script | What it does |
|---|---|
| `npm start` | Dev server on port 3000 |
| `npm run build` | Production build into `build/`, then checks the generated service worker |
| `npm run serve` | Serves the built `build/` folder (`vite preview`) |
| `npm test` | Runs all Vitest tests once |
| `npm run test:watch` | Vitest in watch mode |
| `npm run test:ui` | Vitest UI |
| `npm run test:coverage` | Coverage report (v8) |
| `npm run test:hooks` / `npm run test:components` | Runs only the hook or component tests |
| `npm run typecheck` | TypeScript check (`tsc`) |
| `npm run lint` / `npm run lint:fix` | Oxlint on `src`, optionally with fixes |
| `npm run format` / `npm run format:fix` | Oxfmt check on `src`, or rewrite the files |
| `npm run brand` | Rebuilds the logo and icons (see [Logo and Icons](#logo-and-icons)) |

There is no `dev` or `preview` script: use `npm start` and `npm run serve`.

## Environment Variables

Vite reads these **at build time** and writes them into the JavaScript bundle. Changing a value on your host has no effect until you rebuild.

!!! warning "`VITE_` variables are public"
    Anyone can read a `VITE_` value in the browser's developer tools. Never put a secret behind a `VITE_` name. Variables without the prefix (such as the Sentry upload token) stay in the build process.

### Read by the app

| Variable | Required | Purpose |
|---|---|---|
| `VITE_POCKETBASE_URL` | Yes | Backend URL, no trailing slash. Without it, the app shows a "Missing PocketBase URL" page instead of the sign-in screen. Also used for the `/api/health` connection check. |
| `VITE_GEOAPIFY_API_KEY` | Yes, for maps | One key for map tiles, address search and routes |
| `VITE_SYSTEM_ENVIRONMENT` | Recommended | `local` (default), `development`, `staging` or `production`. Sets the Sentry environment, shows a corner badge outside production, and shows the version footer on `staging` and `production`. |
| `VITE_PRIVACY_URL` | Recommended | Privacy policy link on the sign-up form |
| `VITE_TERMS_URL` | Recommended | Terms of service link on the sign-up form |
| `VITE_ABOUT_URL` | No | Target of the About link. Falls back to the hosted user guide. |
| `VITE_LAUNCHDARKLY_CLIENT_ID` | No | LaunchDarkly client-side ID. Leave empty to turn flags off (see [Feature Flags](#feature-flags)). |
| `VITE_SENTRY_DSN` | No | Sentry DSN. Empty means no error reports are sent. |
| `VITE_UMAMI_SRC_URL` | No | Umami script URL |
| `VITE_UMAMI_WEBSITE_ID` | No | Umami website ID. Analytics loads only when this and `VITE_UMAMI_SRC_URL` are both set. |
| `VITE_UMAMI_DOMAINS` | No | Comma-separated hostnames Umami records, so preview and localhost traffic stay out |
| `VITE_MAINTENANCE_MODE` | No | `true` shows the maintenance screen instead of the app. Not in `.env.example`. |

`VITE_APP_VERSION` is set by `vite.config.js` from `package.json`. Do not set it yourself.

### Build only

| Variable | Purpose |
|---|---|
| `SENTRY_AUTH_TOKEN`, `SENTRY_ORG`, `SENTRY_PROJECT` | Upload source maps to Sentry during `npm run build` |
| `ANALYZE` | Any value writes a bundle report to `stats.html` |

## Feature Flags

LaunchDarkly is optional. The app reads three flags:

| Flag | Effect when on |
|---|---|
| `maintenance-mode` | Shows the maintenance screen (as does `VITE_MAINTENANCE_MODE=true`) |
| `enable-publisher-role` | Turns on publisher accounts for a congregation: the Publisher role, giving maps to members, "My Maps" for staff, and the People panel with Groups |
| `enable-admin-assistant` | Shows the Mapper Assistant for a congregation |

Without LaunchDarkly every flag is off. On a self-hosted instance with no client ID, publisher accounts and the Mapper Assistant stay hidden. An account that already holds the Publisher role or a map keeps it when the flag is off.

**First paint never waits on LaunchDarkly.** A loader paints at once. LaunchDarkly gets at most 1.5 seconds on a cold start, and later loads start from flags cached in `localStorage`. If it fails or has no client ID, the app runs with flags off.

How the app identifies people to LaunchDarkly:

- Signed-out visitors, including people who open a share link, all share one anonymous key. So do not run percentage rollouts on flags that signed-out pages read.
- A signed-in account is a `user` keyed by its id, with its roles, congregations and group names. Staff also send the open congregation. Name and email are private attributes.

## Sentry

Set `VITE_SENTRY_DSN` to send browser errors to Sentry. Setup lives in `instrument.js`, which loads before the rest of the app.

- Error reporting only: tracing is off and there is no session replay.
- Data collection is restrictive: no user IP, cookies, or request headers and bodies. Share-link ids and query strings are removed from URLs.
- Network drops, aborted requests and errors from browser extensions are dropped.
- Each event carries the environment (`VITE_SYSTEM_ENVIRONMENT`) and the release (`VITE_APP_VERSION`).

To get readable stack traces, set `SENTRY_AUTH_TOKEN`, `SENTRY_ORG` and `SENTRY_PROJECT` for the build. The build makes hidden source maps, uploads them, then deletes the `.map` files from `build/` so they are never served.

## Umami

Set `VITE_UMAMI_SRC_URL` and `VITE_UMAMI_WEBSITE_ID` to turn on Umami. The app records page views and named events (for example a language change or an address status update). Signed-in sessions are tagged with the congregation code and role only, never a name or email. Analytics never blocks the app; if the script fails to load, events are dropped.

## Geoapify

`VITE_GEOAPIFY_API_KEY` covers three Geoapify services: map tiles, address search (autocomplete) and routing for directions. All three share one key and one quota, so if the key is missing or over quota, all three fail together. Get a key at [geoapify.com](https://www.geoapify.com).

## Building and Deploying

```bash
npm run build
```

The build:

- regenerates `public/changelog.json` and `public/version.json`
- writes everything to **`build/`** (not Vite's default `dist/`), targeting modern browsers only (`esnext`)
- splits code into vendor chunks and gives each language its own chunk
- generates the service worker (`build/sw.js`) and fails if it does not take over open pages at once
- uploads and deletes source maps when the Sentry build variables are set

Serve `build/` from any static host. The hosted service builds it on Coolify (Railpack, which reads `engines.node`) and serves it with nginx. Whatever host you use:

- Serve over HTTPS. The service worker, location and sharing need it.
- Send every unknown path to `index.html`, so a deep link such as `/map/<id>` opens on a cold load.
- Never cache `index.html`, `sw.js` or `version.json`. Cache `/assets/` for a long time; the file names carry content hashes.
- Keep the previous builds' `/assets/` files for a while after a deploy, so a phone still running an older build can load its lazy chunks.
- Add your frontend domain to the backend's allowed origins (`PB_ALLOW_ORIGINS`).
- If a reverse proxy sits in front of PocketBase, turn off response buffering, or realtime updates stall.

A minimal nginx example:

```nginx
server {
    listen 80;
    server_name your-domain.com;
    root /var/www/ministry-mapper/build;
    index index.html;

    location / {
        try_files $uri $uri/ /index.html;
    }

    location = /index.html { add_header Cache-Control "no-cache"; }
    location = /sw.js { add_header Cache-Control "no-cache"; }
    location = /version.json { add_header Cache-Control "no-cache"; }

    location /assets/ {
        add_header Cache-Control "public, max-age=31536000, immutable";
    }
}
```

## App Updates

The app is a Progressive Web App. A hand-written manifest ships at `public/site.webmanifest` (the PWA plugin runs with `manifest: false`), and the service worker precaches the app shell. Translation chunks are not precached; each one is cached the first time it is used.

How a new build reaches people:

1. **Checks.** The app checks for a new build when it starts, when a tab comes back into view (at most every 5 minutes), every hour, and when it resumes from the app switcher. It fetches `/version.json` without the cache and asks the service worker to update.
2. **Takeover.** A new service worker takes over open pages at once. `scripts/check-sw.js` fails the build if it would wait instead.
3. **Loading the new build.** The app shows an "Update Available" toast with a **Reload** button. If the person does not tap it, the new build loads by itself when they come back after 30 minutes or more away, or when they move to another screen (for example another address, map view or territory). These automatic reloads wait while the device is offline, while a dialog is open, or while a text field has focus, so nobody loses work.
4. **Forced updates.** Set `"minVersion"` in `package.json` to make older clients drop their cached app and reload without asking. Edits waiting to sync stay safe in IndexedDB.
5. **Missing chunks.** If a lazy chunk from an old build is gone, the app reloads once. If that fails, it drops the service worker and its cache and reloads again. After that it stops and shows the error screen.

## Logo and Icons

All icons come from one drawing, `brand/logo.svg`. To change the logo:

```bash
npx wrangler login     # once; the upload needs a Cloudflare sign-in
npm run brand -- path/to/new-logo.svg
```

Run `npm run brand` with no file to rebuild from the current logo. The script (`scripts/brand.mjs`) checks the SVG, builds the favicon and the phone and desktop icons, uploads them to a new fingerprinted folder in the project's Cloudflare R2 bucket, and writes that folder into `brand/release.json`, `index.html` and `public/site.webmanifest`. It also writes `brand/google-oauth-logo-120x120.png`, which you upload by hand in Google Cloud for the "Sign in with Google" screen.

Don't do these steps by hand. The bucket and asset host are fixed in `scripts/brand.mjs` and `src/utils/constants.ts`, so a fork must point them at its own storage. Never overwrite or delete a published folder: phones on older builds keep asking for it. After running it, run the tests (`src/utils/brand.test.ts` checks the files agree), look at the logo in `npm start`, and commit.

## Languages

The app ships 8 languages: English (`en`), Español (`es`), Bahasa Indonesia (`id`), 日本語 (`ja`), 한국어 (`ko`), B. Melayu (`ms`), தமிழ் (`ta`) and 中文 (`zh`).

- People pick a language in the app. A saved choice wins; otherwise the app follows the browser. Regional codes such as `zh-TW` fall back to the base language, and English fills any missing key.
- Each language loads as its own chunk, on demand.
- Locale files are `src/i18n/locales/<code>/translation.json`. All eight must have the same keys; `src/i18n/locales.test.ts` fails otherwise.

To add a language, add its `translation.json` with every key from English, add it to `LANGUAGE_OPTIONS` in `src/i18n/LanguageContext.tsx` and to `SUPPORTED_LOCALES` in `scripts/prebuild.js`, and update `src/i18n/locales.test.ts`.

## Code Quality and CI

- **Oxlint** (`.oxlintrc.json`) lints and **Oxfmt** (`.oxfmtrc.json`) formats: double quotes, no trailing commas, 2-space indent.
- Unused variables and parameters take a `_` prefix.
- The Husky pre-commit hook runs lint-staged: Oxfmt, then `oxlint --fix --deny-warnings`, so any lint warning blocks a commit.
- The commit-msg hook runs commitlint. Messages must follow [Conventional Commits](https://www.conventionalcommits.org) (`feat:`, `fix:`, `chore:` ...), because semantic-release sets the version from them.
- CI (`.github/workflows/checks.yaml`, on pull requests to `master` and `staging`) runs format, lint, typecheck, test and build.
- A push to `master` (`release.yaml`) runs the same checks, then semantic-release, then calls the Coolify deploy webhook with a `POST`.
- Tests sit beside the code they cover (`useX.test.ts` next to `useX.ts`). Component tests render through `src/utils/test/test-wrapper.tsx`.

## Troubleshooting

### "Missing PocketBase URL" page

`VITE_POCKETBASE_URL` was not set when the app was built. Set it in the build environment and rebuild.

### Cannot connect to the backend

- Check `VITE_POCKETBASE_URL` (no trailing slash) and that the backend is running.
- Make sure the backend's allowed origins include your frontend domain.
- Look at the browser's Network tab for the exact error.

### Maps are blank or search finds nothing

- Check that `VITE_GEOAPIFY_API_KEY` was set at build time.
- Check your Geoapify quota. Look for `401` or `403` responses from Geoapify in the Network tab.

### Publisher accounts or the Mapper Assistant are missing

Both sit behind LaunchDarkly flags (see [Feature Flags](#feature-flags)). Without LaunchDarkly they stay off. The assistant also needs the backend's `OPENAI_API_KEY`.

### Installed app stays on an old version

- Check that `/version.json` is in the deployed output and returns JSON, not the HTML page.
- Check that `index.html`, `sw.js` and `version.json` are not cached by your host or CDN.

### Realtime updates stop

- Turn off response buffering on any proxy in front of PocketBase.
- Check the browser console for errors on the event stream.
