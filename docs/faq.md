# FAQ

## General

### What is Ministry Mapper?

Ministry Mapper is a web app that helps congregations manage door-to-door territories. It replaces paper territory slips. A congregation has territories, each territory has maps, and each map has addresses whose status publishers record as they go. It runs in any modern browser, on a phone or a computer.

### How do I access Ministry Mapper?

**Recommended**: use the hosted service at **[ministry-mapper.com](https://ministry-mapper.com)**.

1. Sign up with your name, email and a password, or use **Continue with Google** or **Continue with Apple**.
2. If you signed up with a password, verify your email address.
3. Ask your congregation's administrator for a role.

If an administrator invited you by email, skip these steps and tap **Sign in** in the email.

**Alternative**: self-hosting (not recommended). See the [Self-hosting guide](self-hosting.md).

### How do I sign in?

Pick any of these on the sign-in page:

- **Email me a code.** We email you a 6-digit code. It works for 10 minutes, and you need no password.
- **Continue with Google.**
- **Continue with Apple.** If you already have an account, choose **Share My Email** when Apple asks. If you hide your email, Apple sends a different address and a separate account is created.

To use a password, tap **Use a password instead**. On ministry-mapper.com, a code is then emailed to you as a second step.

Google and Apple sign-in work from an installed Home Screen app too.

### Is Ministry Mapper free to use?

The hosted service is provided at no cost. The source code is free and open source. If you self-host, you pay for your own hosting and any optional services (such as Geoapify, Sentry or OpenAI).

### What languages does Ministry Mapper support?

Ministry Mapper comes in 8 languages: English, Español, Bahasa Indonesia, 日本語 (Japanese), 한국어 (Korean), B. Melayu (Malay), தமிழ் (Tamil) and 中文 (Chinese).

On your first visit it follows your browser's language. To change it, use the Language button in the sidebar, on the sign-in screen, or on the map page. Your choice is saved on that device.

### What can each user role do?

An administrator gives each account a role. One person can hold a different role in each congregation.

- **Read-Only**: view territories, maps, progress and directions, and post messages. Addresses and settings stay unchanged.
- **Conductor**: everything Read-Only can do, plus give out maps, share quick links, and add and update addresses.
- **Administrator**: everything a Conductor can do, plus create, reset and delete territories, create maps, move maps, add or remove floors and units, manage people and roles, generate reports, and change congregation settings.
- **Publisher**: sees and works only the maps given to their account. This role exists only where the congregation has publisher accounts switched on (see below).

### How do share links work?

A share link opens exactly one map. It carries its own access, so the person who opens it needs no account and does not sign in.

- A conductor or administrator creates the link, optionally with the publisher's name, and shares it.
- The link shows that one map only.
- It expires after a time the congregation sets. After that it shows "This link has expired".
- An administrator can delete a link at any time.

**Important**: anyone holding a link can open that map. Never post one to a public status or story, such as WhatsApp Status. If one is shared by mistake, remove the post and tell a conductor or administrator so they can delete it and send a new one. Administrators can shorten the link expiry to lower the risk.

### What are publisher accounts and "My Maps"?

Publisher accounts let a conductor give a map to a member's account instead of sending a link. They are switched on per congregation, so your congregation may not have them yet.

- A **publisher** signs in and sees **My Maps**: every map given to their account, which appears by itself. They see nothing else.
- Staff (read-only, conductors and administrators) also get **My Maps** in the sidebar for maps given to them.
- One map can be given to several people at once. The map leaves My Maps when the conductor takes it back or it expires.
- To hear about a new map, switch on **Email me when I am given a map** in your profile, or tap **Turn on** on My Maps for phone notifications. On an iPhone, notifications need the app on your Home Screen.

### What are People and member groups?

Where publisher accounts are switched on, administrators get a **People** panel. It holds the member list and **Groups**. Elsewhere they get **Manage Members**, with the member list only.

Groups are your own labels, such as field service groups, a language group or visitors. A person can be in more than one group. When you give someone a map, you can narrow the member list to one group. Deleting a group only removes the group; its members and their maps stay as they are.

### What is the Mapper Assistant?

The Mapper Assistant lets staff ask about their territories in their own words, for example "Which territories have not been worked for months?" or "Which maps are nearest me?". Conductors and administrators can also ask for changes, such as giving out maps. Administrators can also create territories and maps, even from a file or photos, or give someone access. There is a daily question limit.

- **Nothing changes until you confirm.** A change shows as a card that you check and confirm first.
- **Most changes can be undone** for a few minutes after you confirm.
- **Names in your records are hidden from the AI.** It sees placeholders instead. Other names you type, or that appear in notes or photos, may still be sent.
- **Answers can be wrong.** Each answer shows the data it used, so you can check it.

### How do I find certain addresses on a map?

Tap **Filter** on a map and pick the statuses or household types you want. Matching addresses are highlighted and the rest are greyed out. Use it to focus on, for example, Not Home addresses.

### What is the Next button on a map?

It helps you finish a map. Once a map is more than 90% done, or while a filter is on, a **Next** button appears in the bottom bar (at the end of the map's button row on admin screens), and the map shows how many addresses still need a call. Each tap takes you to the next one and marks it with a ring. After the last one it starts again from the top, and it disappears when none are left.

On maps with more than one floor, a small number beside each floor shows how many addresses there still need a call.

### How do I save a house's location?

On single-storey (landed) maps, the address form has a location field:

- **Use my location** saves your device's current position in one tap, which is easiest while you stand at the house.
- **On map** lets you search for a place or tap to place the pin.

Addresses with no pin show "No pin set" and do not appear in Map View.

### How do real-time updates work?

When someone records a call, everyone else on the same map sees it within moments, with no refresh. The app keeps a Server-Sent Events stream open to the backend. If the stream drops, the app reconnects and reloads the map to catch up.

**For self-hosting**: if a reverse proxy sits in front of the backend, turn off response buffering (`proxy_buffering off;` in nginx), or updates stall.

### Can Ministry Mapper work offline?

Partly.

- **Maps you have opened load from the device** when the signal is weak or gone, with your unsent changes shown. A share link also keeps its instructions and messages, and **My Maps** keeps its last list.
- **Address updates are queued.** An update saved offline stays on the device and is sent when the connection returns. A counter shows how many are still waiting.
- **Other actions need a connection**: creating territories or maps, giving out maps, managing people, changing settings, generating reports and using the assistant.
- **The queue needs browser storage.** Where IndexedDB is blocked, such as Safari Private Browsing, updates go straight to the server and there is no offline queue.

### Can I change the app's colours or theme?

Yes. Open Theme Settings from the palette icon. Pick Light, Dark or System, and one of five colour themes: Classic, Tangerine, Perpetuity, Cosmic Night or Mocha Mousse. Changes apply at once and are saved on that device. Status colours stay the same in every theme, so a status always looks the same.

### Can I install Ministry Mapper as an app?

Yes. On a phone, tap **Add to Home Screen** in your account menu. See [Install on your phone](user-guide/settings.md#install-on-your-phone).

### How do app updates work?

The app checks for a new version on its own. When one is ready, an **Update Available** message appears with a **Reload** button. If you don't tap it, the new version loads the next time you move to another screen, or when you come back after 30 minutes or more. It never reloads while you are offline, typing, or have a dialog open, so you don't lose work.

## Privacy

### What privacy laws should I consider?

Ministry Mapper stores home addresses, which data protection laws may cover. These laws differ between countries, for example GDPR in Europe and CCPA in California. Check what applies where you are, and get legal advice if you are unsure. If you self-host, you are fully responsible for compliance.

### What data does Ministry Mapper store?

**Accounts**: name, email address, a hashed password, your role in each congregation, the member groups you are in, your last sign-in time, and the push address of each device you turned notifications on for.

**Territories**: territory and map names, addresses, household types, map and house locations, the status of each address and its not-home count, notes about properties, messages, who made each update and when, and the maps given out through links or to accounts.

**Audit logs** (not shown in the app): address status changes, links given and removed, and roles given, changed and removed.

**Assistant**: questions asked to the Mapper Assistant, with their answers, kept for 90 days after a conversation's last question.

**Sent to other services**:

- OpenAI receives assistant questions and attached files, with known names replaced, and attached photos as they are. If the message digest summary is on, it also receives the text of unread messages from publishers and conductors. Reports and note emails do not use it.
- MailerSend delivers emails such as digests, reports and notices.
- Geoapify serves map tiles, address search and directions.
- Sentry receives error reports, if set up.
- Your browser's push service (Apple, Google, Mozilla or Microsoft) delivers phone notifications, encrypted, if you turn them on.

See the [Privacy Policy](privacy-policy.md) for the full list.

## Self-hosting and development

These pages cover running your own server and working on the code:

- [Self-hosting](self-hosting.md): set up the backend, backups and the frontend.
- [Backend setup](backend-setup.md) and [Frontend setup](frontend-setup.md): every setting, flag and build step.
- [Architecture](architecture.md): how the parts fit together.

Publisher accounts, email invitations and the Mapper Assistant stay off on a self-hosted server until you switch on their flags. See [Feature flags](frontend-setup.md#feature-flags).

## Report a bug or ask for a feature

Search [GitHub Issues](https://github.com/rimorin/ministry-mapper-v2/issues) first. If it isn't there, open an issue with what happened, the steps to repeat it, and your browser and device. Leave out any private data. Volunteers maintain Ministry Mapper, so new features depend on their time.

## Still have questions?

See [Troubleshooting](user-guide/troubleshooting.md), or ask your congregation's administrator.
