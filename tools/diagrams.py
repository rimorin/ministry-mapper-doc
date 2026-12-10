"""Draw the docs diagrams as light and dark SVGs in docs/assets/diagrams/.

Run from the repo root: python3 tools/diagrams.py
"""

from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "docs" / "assets" / "diagrams"

THEMES = {
    "light": dict(text="#18181b", muted="#71717a", line="#d4d4d8", box="#ffffff", cell="#f4f4f5", hi="#18181b", hitext="#ffffff"),
    "dark": dict(text="#fafafa", muted="#a1a1aa", line="#3f3f46", box="#18181b", cell="#27272a", hi="#fafafa", hitext="#18181b"),
}
SANS = "Inter, -apple-system, 'Segoe UI', Roboto, sans-serif"
MONO = "'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, monospace"


class Svg:
    def __init__(self, c, w, h, title):
        self.c, self.w, self.h = c, w, h
        self.o = [
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="{SANS}">',
            f"<title>{title}</title>",
            f'<defs><marker id="a" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="8" markerHeight="8" orient="auto">'
            f'<path d="M0 0L8 4L0 8z" fill="{c["muted"]}"/></marker></defs>',
        ]

    def rect(self, x, y, w, h, r=8, fill=None, stroke=None, dash=None):
        fill = self.c["box"] if fill is None else fill
        stroke = self.c["line"] if stroke is None else stroke
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}"{d}/>')

    def text(self, x, y, s, size=12, weight=400, fill=None, anchor="start", mono=False):
        fill = self.c["muted"] if fill is None else fill
        font = f' font-family="{MONO}"' if mono else ""
        s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        self.o.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"{font}>{s}</text>')

    def label(self, x, y, title, *lines):
        self.text(x, y, title, 14, 600, self.c["text"])
        for i, line in enumerate(lines):
            self.text(x, y + 18 * (i + 1), line)

    def line(self, *pts, arrow=False):
        d = " ".join(f"{'M' if i == 0 else 'L'}{x} {y}" for i, (x, y) in enumerate(pts))
        m = ' marker-end="url(#a)"' if arrow else ""
        self.o.append(f'<path d="{d}" fill="none" stroke="{self.c["muted"]}"{m}/>')

    def write(self, name, theme):
        self.o.append("</svg>")
        (OUT / f"{name}-{theme}.svg").write_text("\n".join(self.o) + "\n")


def terms(c):
    s = Svg(c, 440, 500, "A congregation holds territories, a territory holds maps, and a map holds addresses")
    s.rect(0.5, 0.5, 439, 499, 12, fill="none")
    s.label(20, 32, "Congregation", "Riverside")
    s.rect(16.5, 64.5, 407, 352, 10, fill="none")
    s.label(32, 92, "Territory", "T01 · Riverside North")
    mx, my, mw = 32.5, 124.5, 375
    s.rect(mx, my, mw, 162)
    s.label(mx + 14, my + 26, "Map: block of flats", "101 Garden Avenue")
    gx, gy, cw, ch = mx + 54, my + 64, 40, 24
    for i, u in enumerate(["01", "02", "03", "04"]):
        s.text(gx + i * (cw + 4) + cw / 2, gy - 6, u, 10, anchor="middle")
    for r, f in enumerate(["3", "2", "1"]):
        y = gy + r * (ch + 4)
        s.text(gx - 10, y + 16, f"Floor {f}", 10, anchor="end")
        for i in range(4):
            hi = (r, i) == (1, 3)
            s.rect(gx + i * (cw + 4), y, cw, ch, 4, fill=c["hi"] if hi else c["cell"], stroke="none")
            if hi:
                s.text(gx + i * (cw + 4) + cw / 2, y + 16, "#02-04", 10, 600, c["hitext"], "middle")
    end, mid = gx + 4 * (cw + 4), gy + ch + 4 + ch / 2
    s.line((end - 4, mid), (end + 8, mid))
    s.text(end + 14, mid + 4, "Address", 12, 600, c["text"])
    sy = my + 174
    s.rect(mx, sy, mw, 106)
    s.label(mx + 14, sy + 26, "Map: street of houses", "Maple Street")
    hx, hy, hw, hh = mx + 14, sy + 58, 48, 34
    for i, n in enumerate(["2", "4", "6", "8"]):
        hi = i == 3
        s.rect(hx + i * (hw + 6), hy, hw, hh, 4, fill=c["hi"] if hi else c["cell"], stroke="none")
        s.text(hx + i * (hw + 6) + hw / 2, hy + 21, n, 11, 600 if hi else 400, c["hitext"] if hi else c["muted"], "middle")
    end = hx + 4 * (hw + 6)
    s.line((end - 6, hy + hh / 2), (end + 8, hy + hh / 2))
    s.text(end + 14, hy + hh / 2 + 4, "Address", 12, 600, c["text"])
    tw = (407 - 16) / 3
    for i, t in enumerate(["T02", "T03", "T04"]):
        x = 16.5 + i * (tw + 8)
        s.rect(x, 432.5, tw, 50, 8, fill="none", dash="4 3")
        s.text(x + tw / 2, 462.5, f"Territory {t}", anchor="middle")
    return s


def system(c):
    s = Svg(c, 480, 520, "The browser talks to the backend container, which stores data in SQLite and calls outside services")
    s.rect(0.5, 0.5, 479, 64)
    s.label(16, 28, "Browser or installed PWA", "React app: staff shell, My Maps, share-link map page")
    s.line((80, 65), (80, 178), arrow=True)
    s.text(92, 126, "REST + realtime (SSE)")
    s.line((380, 65), (380, 88), arrow=True)
    s.rect(260.5, 90.5, 219, 72, fill="none", dash="4 3")
    s.label(274, 114, "Called from the browser", "Geoapify: tiles, search, routes", "LaunchDarkly, Sentry, Umami")
    s.rect(0.5, 180.5, 479, 232)
    s.text(16, 208, "Backend container (port 8080)", 14, 600, c["text"])
    rows = [
        ("PocketBase", "auth, records, realtime, admin dashboard"),
        ("Custom routes", "/map/* /territory/* /address/* /assistant/* ..."),
        ("Hooks", "access scope, progress, audit logs, notices"),
        ("Scheduler", "cron jobs, each behind a LaunchDarkly flag"),
        ("Assistant", "the Mapper Assistant, backed by OpenAI"),
    ]
    for i, (k, v) in enumerate(rows):
        y = 236 + i * 22
        s.text(16, y, k, 12, 600, c["text"])
        s.text(116, y, v)
    s.rect(16.5, 356.5, 150, 40, 6, fill=c["cell"], stroke="none")
    s.text(91.5, 381, "SQLite in /app/pb_data", 11, 600, c["text"], "middle")
    s.line((167, 376.5), (312, 376.5), arrow=True)
    s.text(240, 370, "Litestream", 11, anchor="middle")
    s.rect(314.5, 356.5, 150, 40, 6, fill=c["cell"], stroke="none")
    s.text(389.5, 381, "Cloudflare R2", 11, 600, c["text"], "middle")
    s.line((80, 413), (80, 446), arrow=True)
    s.rect(0.5, 448.5, 479, 70, fill="none", dash="4 3")
    s.label(16, 472, "Called from the backend", "MailerSend (app email), SMTP (sign-in email),", "OpenAI, LaunchDarkly, Sentry, web push services")
    return s


def tree(c):
    rows = [
        (0, "congregations", ""),
        (1, "territories", ""),
        (2, "maps", ""),
        (3, "addresses", ""),
        (4, "address_options", "→ options"),
        (3, "assignments", "→ users (assignees)"),
        (3, "messages", ""),
        (1, "options", "household types"),
        (1, "roles", "← users"),
        (1, "groups", "→ users (members)"),
        (1, "addresses_log", "and the other audit logs"),
        (1, "assistant_conversations", ""),
        (2, "assistant_questions", ""),
        (1, "assistant_name_links", "→ users"),
    ]
    step, ind, nh = 34, 28, 26
    s = Svg(c, 400, len(rows) * step + 6, "Collections and how they link: almost every record belongs to a congregation")
    last_child = {}
    for i, (lvl, _, _) in enumerate(rows):
        for j in range(i - 1, -1, -1):
            if rows[j][0] < lvl:
                last_child[j] = i
                break
    for i, (lvl, name, note) in enumerate(rows):
        x, y = 0.5 + lvl * ind, 3.5 + i * step
        if i in last_child:
            px = x + 12
            s.line((px, y + nh), (px, 3.5 + last_child[i] * step + nh / 2))
        if lvl:
            s.line((x - ind + 12, y + nh / 2), (x, y + nh / 2))
        w = len(name) * 7.2 + 18
        s.rect(x, y, w, nh, 6, fill=c["cell"] if lvl else c["hi"], stroke="none")
        s.text(x + 10, y + 17, name, 12, 500, c["text"] if lvl else c["hitext"], mono=True)
        if note:
            s.text(x + w + 10, y + 17, note)
    return s


def selfhost(c):
    s = Svg(c, 480, 454, "The browser reaches a static host for the front end and a reverse proxy for the backend; Litestream copies the database to a bucket")
    def box(x, y, w, title, sub=""):
        s.rect(x, y, w, 52 if sub else 40, 6)
        s.text(x + 12, y + 24, title, 13, 600, c["text"])
        if sub:
            s.text(x + 12, y + 42, sub, 11)
    box(140.5, 0.5, 199, "Browser")
    s.line((200, 41), (200, 64), (100, 64), (100, 94), arrow=True)
    s.line((280, 41), (280, 64), (370, 64), (370, 94), arrow=True)
    s.text(150, 58, "HTTPS", 11, anchor="middle")
    s.text(330, 58, "HTTPS", 11, anchor="middle")
    box(0.5, 96.5, 199, "Static host", "serves the front end")
    s.line((100, 149), (100, 178), arrow=True)
    box(0.5, 180.5, 199, "Frontend files", "build/")
    box(260.5, 96.5, 219, "Reverse proxy", "TLS for the API hostname")
    s.line((370, 149), (370, 178), arrow=True)
    box(260.5, 180.5, 219, "Backend container", "port 8080")
    s.line((370, 233), (370, 262), arrow=True)
    box(260.5, 264.5, 219, "pb_data/", "a volume on the server")
    s.line((370, 317), (370, 346), arrow=True)
    box(260.5, 348.5, 219, "Litestream sidecar", "copies every change")
    s.line((260, 374.5), (100, 374.5), (100, 398), arrow=True)
    box(0.5, 400.5, 199, "S3-compatible bucket", "the backups")
    return s


for name, draw in {"terms": terms, "system": system, "data-model": tree, "self-hosting": selfhost}.items():
    for theme, c in THEMES.items():
        draw(c).write(name, theme)
