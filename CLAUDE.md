# CLAUDE.md

User and technical docs for Ministry Mapper, live at **doc.ministry-mapper.com** (`docs.` is a dead name). MkDocs Material: pages in `docs/`, screenshots in `docs/assets/screenshots/`, styling in `docs/stylesheets/extra.css`, nav in `mkdocs.yml`. The app is `../ministry-mapper-v2` (front end) and `../ministry-mapper-be` (backend). For a full refresh with new screenshots, run the `update-docs` skill from the front-end repo.

## Publishing

- `mkdocs/bin/mkdocs build --strict` must pass (`mkdocs/` is a venv; `site/` is not committed).
- Pushing to `main` publishes at once: the `ci` workflow runs `mkdocs gh-deploy`. Commit straight to `main` with a `docs:` message, then `gh run watch` the `ci` run, wait for the "pages build and deployment" run it starts, and check the live page with `curl "<url>?v=$RANDOM"`: the site caches for 10 minutes, so a plain request or a browser can show the old version.
- CI pins `mkdocs-material~=9.8` and `mkdocs-glightbox~=0.5` (tap to zoom on images); keep the local venv on the same versions. Material is in maintenance mode until 5 May 2027, and Zensical (same team, reads `mkdocs.yml`, has glightbox built in) is its successor. Plan that move before then; add no other plugins in the meantime.

## Requirements

The bar: **simple, elegant, understated, easy to follow, super clean.** A publisher who has never seen the app can do the task from the page alone, on a phone, without rereading.

**Accurate**
- Check every claim against the app code; take UI labels from `src/i18n/locales/en/translation.json` in the front end and write them in bold exactly as on screen. Leave out what you cannot verify.
- The Mapper Assistant page follows the backend's `internal/assistant/`: `guide.go` (`toolGuides`, every request type with examples), `policy.go` (`toolRoles`, the lowest role for each) and the limits in `guideNote`. Every request type gets an example or a mention under the lowest role that has it; a new one joins an existing group, or a summary line, rather than adding a section.
- Describe production (`origin/master` of both app repos). Features behind the per-congregation `enable-publisher-role` flag get a note that they are switched on per congregation. The Mapper Assistant (`enable-admin-assistant`) is on for every congregation, so it gets no such note.

**Simple**
- Short sentences (about 20 words at most), everyday words, active voice, "you". Explain a term the first time, or link to [Key terms](docs/user-guide/terms.md), which defines each app word once; a new term goes there, not on every page. Technical names belong on the technical pages only.
- Lead with the answer or the action. One idea per paragraph, three sentences at most.

**Easy to follow**
- The user guide is one page per job in `docs/user-guide/`, grouped in the nav by role (Start here, Publishers, Conductors, Administrators, Help). `user-guide/index.md` must stay at `/user-guide/`: the app links there.
- One job per page, said in its first line; never open a page with a note box. Link to another page instead of repeating it.
- Headings are tasks ("Assign a map", not "Assignment management"), in sentence case, at most three levels deep. Never "Overview" or "Introduction".
- Steps are numbered, one action each, in the order you tap, about seven at most. Say where the button is before what it does; start an optional step with "Optional:".
- Troubleshooting gets one heading per problem, named the way the reader sees it ("I can't sign in", or the exact message).
- One screenshot per task, placed right after the step it shows. No screenshot that only repeats the text.

**Super clean**
- Cut marketing, feature boasts, "Best practices", "Conclusion", "Key takeaways", changelogs (release notes live in the app), version counts and other numbers that go stale.
- Tables only to compare things; at most one admonition (note, tip or warning) per section; no emoji.
- No duplicated tables or lists across pages; no empty or one-line sections. Trim before you add: an update should leave a page the same length or shorter. Limits: a user guide page under 200 lines, every other page under 500.

**Understated look**
- Neutral black, white and greys. The brand red is for links, hover and the numbered markers on screenshots only: no coloured blocks, gradients, cards, badges or icons.
- White space instead of boxes; thin borders only where they separate.
- Inter for text and JetBrains Mono for code, self-hosted by the `privacy` plugin, so no page loads anything from another site.
- Note boxes stay quiet: a thin coloured left edge on a grey background, no filled title bar.
- The home page stays one quiet column: title, one line, two buttons, the intro video, four links, a note. No screenshots on it. The video (`assets/intro.mp4`) is recorded by the `update-docs` skill, never edited by hand; it waits for a tap to play.
- Diagrams are SVGs in `docs/assets/diagrams/`, drawn in the same greys by `tools/diagrams.py` (edit it and run `python3 tools/diagrams.py`; never hand-edit the SVGs), with a light and a dark file shown through `#only-light` and `#only-dark`. Use a diagram, not a text drawing in a code block, for anything with boxes and arrows.
- Busy screens get small numbered markers that match a numbered list under the screenshot; the `update-docs` skill draws them.
- `extra.css` frames every screenshot; phone shots take `{ width="320" }` and assistant panel crops `{ width="360" }`. No inline styles, and no raw HTML outside the home page.
- Check any change to the look in light, dark and at phone width before pushing.

**Safe**
- Never put server IPs, tokens or env values in the docs: the repos are public. Screenshots and examples show only the made-up "Riverside" congregation (T01, 101 Garden Avenue, Sarah Wong and the other demo members), never real data.
- The privacy policy and terms get factual corrections only; name each one to the user.
- Grep the other pages for anchors into a page you restructure.
