# User Guide

This guide shows how to use Ministry Mapper, task by task. Jump to the part that fits what you do:

- **Everyone**: [Sign in and accounts](#sign-in-and-accounts), [Roles](#understanding-user-roles), [Settings](#settings)
- **Publishers**: [Work a map](#work-a-map) and, with an account, [My Maps](#my-maps)
- **Conductors**: [Give out and follow maps](#conductors)
- **Administrators**: [Set up and run the congregation](#administrators)

New here? Start with [Getting Started](getting-started.md). For short answers, see the [FAQ](faq.md).

---

## Sign in and accounts {#sign-in-and-accounts}

You need an account only to manage territories or to receive maps under **My Maps**. A publisher who works from a share link needs no account. See [Open a map](#open-a-map).

### Create an account

![Sign up page](assets/screenshots/sign_up.png){ width="320" }

1. Open [ministry-mapper.com](https://ministry-mapper.com) and tap **Sign up**.
2. Enter your **Name**, **Email address** and **Password**. The password needs at least 6 characters, with a number and a capital letter.
3. Tap **Sign up**. Open the link in the email we send you, then come back and tap **I've verified, continue**.

You can also tap **Continue with Google**, or **Continue with Apple** where your server offers it. These skip the password and the verification email.

!!! tip "Sign in with Apple"
    When Apple asks, choose **Share My Email**. If you hide your email, Apple sends a relay address and you get a second, empty account.

### Sign in

![Sign in page](assets/screenshots/sign_in.png){ width="320" }

Enter your email and password and tap **Sign in**, or use **Continue with Google** or **Continue with Apple**.

Some servers ask for a one-time code after the password. You then see **Check your email**. Type the 4-digit code from the email. Tap **Send a new code** if it does not arrive or has expired.

![Enter the 4-digit code](assets/screenshots/otp_verification_page.png){ width="320" }

The buttons at the bottom of the page show **About** and **Updates** (release notes), and change the **Theme** and **Language**.

### Forgot your password

![Forgotten your password page](assets/screenshots/forgot_password.png){ width="320" }

Tap **Forgot password?** on the sign-in page, enter your email and tap **Continue**. Open the link in the email and set a new password. Check your spam folder if nothing arrives.

### Waiting for access

A new account belongs to no congregation. After you sign in you see **You're signed in** and "Your account isn't part of a congregation yet."

Ask your administrator to add you with the email shown. **Send my email to my administrator** (or **Copy my email**) helps you send it. The page moves on by itself once they add you; **Check again** refreshes it.

Setting up a new congregation? Use the **Contact us** link on that page.

### Your account menu

On the admin screens, open the sidebar and tap your name under **Account**:

- **Profile**: change your name, and turn **Email me when I am given a map** on or off.
- **Assignments**: the share links you created (conductors and administrators).
- **Change Password**: sends you an email with a reset link.
- **Logout**.

Publisher accounts have their own menu. See [My Maps](#my-maps).

### Inactive accounts

The server turns off unused accounts, and emails warnings first:

- **No role**: an account nobody has added to a congregation gets warnings on day 3 and day 6, and is turned off on day 7.
- **Not signed in**: an account unused for 3 months gets a warning, a final warning at 5 months, and is turned off at 6 months.

Signing in before the deadline keeps the account. If yours was turned off, the sign-in page says so; ask an administrator of your congregation for help.

---

## Roles {#understanding-user-roles}

An administrator gives each account a role in a congregation. One person can hold a different role in each congregation they belong to.

| Role | What it can do |
|---|---|
| **Read Only** | See territories, maps and progress, get directions, filter, and read and post messages. Cannot change addresses. |
| **Conductor** | Everything Read Only can do, plus record visits, add houses, give out maps with **Assign** and **Quick Link**, and see or delete active links. |
| **Admin** (administrator) | Everything a Conductor can do, plus **Personal** links, territories and maps, each map's **Address** menu, congregation **Settings**, **Household Options**, **People**, **Generate Report**, and pinned instructions. |
| **Publisher** | Sees and works only the maps given to their account, under **My Maps**. Never sees the admin screens. |

**People without an account** work from a share link. Anyone with the link can open that one map and record visits until the link ends. They see nothing else.

!!! note "Switched on per congregation"
    The **Publisher** role, **My Maps**, **People** with member groups, and the member picker are switched on one congregation at a time. Until then, the role list shows only **Read Only**, **Conductor** and **Admin**, and maps go out by share link only. An account that already holds the Publisher role or a map keeps it.

!!! warning "Anyone with a share link can open the map"
    Never post a map link to a public status or story, such as WhatsApp Status. If one is shared by mistake, tell a conductor or administrator. They can delete the link at once and send a new one.

---

## Work a map {#work-a-map}

This part is for anyone recording visits: publishers on a link or with an account, and conductors and administrators on the admin screens. The screens are from a phone.

### Open a map

Tap the share link your conductor sent you. The map opens straight away, with no sign-in. Publishers with an account open maps from [My Maps](#my-maps) instead.

![A street of houses on a phone](assets/screenshots/publisher_assignment_screen.png){ width="320" }

- The map's name is at the top, with a countdown such as **Expires 23h 58m**.
- **Progress** at the bottom shows how much of the map is done.
- The bottom bar holds **Messages**, **Map View** (streets of houses only), **Filter**, **Next** (near the end), **Directions** and **More**.

A map is one of two types:

- **Single-Story**: a street of houses, shown as cards in order.
- **Multi-story**: a block of flats, shown as a grid. Each row is a floor and each column a unit.

![A block of flats on a phone](assets/screenshots/multi_story_map.png){ width="320" }

### Read the map

Each address shows its status, its household type and any note:

| Mark | Meaning |
|---|---|
| Blank | **Not Done**: nobody has called yet |
| Green tick | **Done** |
| Envelope with a number | **Not Home**, and how many tries so far |
| Red circle with a line | **DNC** (do not call) |
| Purple cross | **Invalid** |
| Small code, such as `cn` | The household type, unless it is the default type |
| Page icon | The address has a note |

A green background marks an address that still needs a call. Once a map is 90% done, those addresses stand out more, and the bar at the bottom shows what is left, such as "3 not done". On a block of flats, a small number beside a floor shows how many are left on that floor.

### Record a visit

Tap an address. Pick a status, fill in the details, and tap **Save**.

![Address details](assets/screenshots/address_status_details.png){ width="320" }

| Status | Use it when |
|---|---|
| **Not Done** | You have not called yet. Every address starts here. |
| **Done** | You spoke to someone, or the call is finished. |
| **Not Home** | Nobody answered. Pick the try number. |
| **DNC** | The householder asked not to be called. Pick the date. |
| **Invalid** | The address does not exist or cannot be worked. |

Everyone on the same map sees your change within seconds. The dialog shows who last changed the address and when. **Read Only** members can open an address but cannot save.

#### Not home and the number of tries

![Not Home with Number of tries](assets/screenshots/address_not_home_status.png){ width="320" }

When you pick **Not Home**, choose **1st**, **2nd**, **3rd** or **4th** under **Number of tries**. Your congregation sets how many tries count as done (**No. of Tries** in [Settings](#congregation-settings)). An address that reaches that number counts as done and stops showing as needing a call.

#### Do not call

![DNC with Date of DNC](assets/screenshots/address_do_not_call_status.png){ width="320" }

When you pick **DNC**, the **Date of DNC** is **Today**. Tap **Custom** to pick another date. The date lets administrators review old do-not-call addresses later.

#### Household type and notes

- **Household**: tap to pick one or more types, such as English or Chinese, then **Done**. If your congregation has household types, you must pick at least one. Your administrator sets the list in [Household Options](#household-options).
- **Notes**: short notes about the property, such as "Dog in the yard" or "Gate locked". Do not write names or other personal details.

#### Save a house's location

On a street of houses, each house can have its own pin, so it shows in **Map View**.

- Stand at the house and tap **Use my location**. Your phone asks for permission the first time.
- Or tap **On map** and place the pin yourself.

A house without a pin shows **No pin set**. This works offline too: the phone finds your position by itself and sends the change when you are back online. Flats share one location for the whole block, so they have no pin.

### Add a house

On a street of houses, a **+** card sits at the end of the list. Use it when you find a house that is missing.

![Add property dialog](assets/screenshots/add_more_add.png){ width="320" }

1. Tap **+**.
2. Enter the **Property Number** (for example 1, 2A or B3), and if you like the status, **Household**, pin and **Notes**.
3. Tap **Create**.

The new house goes to the end of the list, and everyone on the map sees it at once. Administrators get a daily email listing houses added this way, and only they can move one into order.

### Filter addresses

Tap **Filter** and pick statuses under **Status**, or household types under **Household**. Matching addresses stay bright and the rest grey out. The button shows how many filters are on, such as **Filter · 2**. Tap **Clear** to remove them.

![Filter addresses](assets/screenshots/map_filter.png){ width="320" }

Use it to focus on one group, such as Not Home addresses or one language.

### Jump to the next address

Near the end of a map, the few addresses left are spread out. A **Next** button then appears in the bottom bar: once the map is 90% done, or straight away when a filter is on.

Tap **Next** to go to the next address that still needs a call. A ring marks it. Keep tapping to go through them all; after the last one it starts again from the top. The button goes away when none are left.

![Ring around the next address](assets/screenshots/next_address_pill.png){ width="320" }

On the admin screens, the same **Next** button sits at the end of each map's row of buttons.

### Map View

On a street of houses, tap **Map View** to see each house as a pin, and **List View** to go back. Each pin shows the house's status and household type. Tap a pin to record a visit.

![Houses as pins in Map View](assets/screenshots/single_story_map_view_mode.png){ width="320" }

Houses with no pin do not appear on the map. A note at the bottom, such as "3 addresses need a pin", lists them. Tap it to open the first one and [save its location](#save-a-houses-location).

### Directions

Tap **Directions** to see the map's location and a route from where you are. Choose **Walk** or **Drive**; the app remembers your choice. The buttons at the top right open the route in Google Maps or Waze.

![Directions with Walk and Drive](assets/screenshots/map_directions.png){ width="320" }

### Messages

Tap **Messages** to read and send notes about the whole map, such as "Block B lift is broken". Type in **Enter message** and tap the send button.

![Messages on a map](assets/screenshots/publisher_messages.png){ width="320" }

- Administrators read every message. Once they have read yours, it shows **Read**.
- Administrators can pin an instruction to a map. It is marked **Pinned**, and the **Messages** button is highlighted until you open it. Read it before you start.

Use **Messages** for the map, and **Notes** for one address.

### Language and theme

Tap **More** for **Language** and **Theme**. See [Settings](#settings).

![More menu with Language and Theme](assets/screenshots/publisher_more_menu.png){ width="320" }

### Work with a weak signal {#work-offline}

Ministry Mapper keeps working in lifts, basements and places with poor coverage. This is called Smart Sync.

- When you tap **Save**, the change is stored on your phone first and the map updates at once. The phone sends it to the server when the connection is ready.
- A 📤 badge at the top shows how many changes are still waiting. A red dot marks each address not yet sent. Both go away once everything is sent.
- A map you opened before can still be read from your phone.

Offline, **Messages**, **Directions**, **Map View** and changing the language are greyed out, because they need the server. Recording visits, **Filter**, **Next** and **Theme** still work.

!!! note
    Smart Sync covers address updates only. Creating territories, giving out maps and other admin work need a live connection.

### When a link ends

A share link lasts a set time. When it runs out, the page shows **Time's up for this map**. If a conductor deletes the link while you have it open, you see **This map was taken back**. Updates you already saved are kept. Ask your conductor for a new link if you need more time.

---

## My Maps (publisher accounts) {#my-maps}

!!! note
    **My Maps** comes with the Publisher role, which is switched on per congregation. See [Roles](#understanding-user-roles).

With a publisher account you do not need to keep links. Sign in, and every map given to your account appears on **My Maps** by itself.

![My Maps](assets/screenshots/my_maps.png){ width="320" }

Each card shows:

- the map and territory, and who you share it with (such as "With Grace Lee")
- progress, with how many are not done and not home
- the time left, such as "Expires in 19h 57m"
- **Read the instructions first**, when an administrator pinned an instruction

Maps are grouped under **Assigned** and **Personal territory** when you have both. If you belong to more than one congregation, their names show under the title.

Tap a card to open the map, then work it as in [Work a map](#work-a-map). When a map ends, **Back to My Maps** takes you back. With nothing assigned you see **No maps right now**; a new map appears by itself.

Turn on **Email me when I am given a map** in your profile to get an email each time.

On a phone, My Maps may offer **Add to Home Screen** so your maps are one tap away.

### Account menu

Tap your initials at the top left.

![My Maps account menu](assets/screenshots/my_maps_account_menu.png){ width="320" }

- **Profile & notifications**: your name, and the email setting above.
- **Language** and **Theme**: see [Settings](#settings).
- **Help**: opens this guide.
- **Logout**.

Conductors and administrators who are given maps find them under **My Maps** in the sidebar.

---

## Conductors {#conductors}

Conductors and administrators work from the admin screens. Everything here is open to both, unless it says otherwise.

### Find your way around

![Admin screen on a computer](assets/screenshots/admin_dashboard.png)

- **Sidebar** (left): **Workspace** shows the open territory with its progress, **My Maps** and **Mapper Assistant**. Administrators also see the **Territory** and **Congregation** menus. Your name, **Updates**, **Theme** and **Language** are at the bottom.
- **Header**: the territory name, list or map view, sort, **Quick Link**, and **New Map** for administrators.
- **Map rows**: each map shows its name, **Not Done** and **Not Home** counts, a progress badge, and buttons: **Personal** (administrators), **Assign**, **Direction**, **Messages**, **Filter** and **Address** (administrators). A street of houses also has **Map View**.

On a phone, tap the menu button at the top left to open the sidebar.

![Sidebar on a phone](assets/screenshots/admin_sidebar_phone.png){ width="300" }

If you belong to more than one congregation, tap the congregation name at the top of the sidebar to switch.

### Choose a territory

Tap the territory name at the top of the screen, or the territory under **Workspace**. **Select Territory** lists every territory with its progress.

![Select Territory as a list](assets/screenshots/territory_selection_list.png)

Tap the map icon to see the territories on a map, each drawn by its boundary with its progress. Tap one to open it.

![Select Territory on a map](assets/screenshots/territory_selection_map.png)

### Read the map list

- **Not Done**: addresses nobody has called yet.
- **Not Home**: addresses where nobody answered, still under the tries limit.
- The **percentage** is how much of the map is done. Done addresses count, and so do Not Home addresses that reached the tries limit. DNC and Invalid addresses are left out, and so are household types not marked countable.

Tap any address to record a visit, as in [Record a visit](#record-a-visit).

### Sort the maps

Tap the sort button (it shows the current order) and pick:

- **Sequence**: the order your administrator set. This is the default.
- **Progress**: least done first, to see what needs work.
- **Proximity**: nearest first, using your location. Each map shows its distance.

![Sort menu](assets/screenshots/map_list_sort.png)

Your choice is kept on this device. Sorting works in list view.

### See maps on a map

Tap the map icon in the header to see every map in the territory as a marker.

![Maps as markers](assets/screenshots/admin_map_view_mode.png)

- The blue ring shows how much of the map is done.
- A green dot on top means the map has an **Assign** link.
- An orange dot below means it has a **Personal** link.
- No dots means no active links.

The **Marker Guide** at the top right explains the same marks.

### Assign a map

1. Tap **Assign** on the map.
2. Fill in **Confirm slip details**:
    - **Members**: pick people with an account. They find the map under **My Maps**.
    - **People without an account**: type names, separated by commas. You get a link to send them.
3. Tap **Confirm**.

![Confirm slip details](assets/screenshots/assigning_publisher_map.png)

In congregations without the Publisher role, the dialog has one field, **Publishers Name**, and you always send the link yourself.

The link lasts as long as **Default Slip Expiry Hours** in congregation [Settings](#congregation-settings).

#### Choose members

Tap **Search members** to open the member picker. The chips at the top narrow the list to a group. **Working a map** lists people who already hold maps, with how many. Tap names, then **Done**.

![Member picker filtered by group](assets/screenshots/member_picker.png)

If a name you type under **People without an account** matches an account, the app offers **Send to their account** instead.

#### Share the link

**Map link is ready** shows who has the map, when it expires, and its counts. It warns **Already assigned** if someone else holds the map.

![Map link is ready](assets/screenshots/map_link_ready.png)

Tap **Share** to send the link through your phone's share sheet, such as WhatsApp. If your browser cannot share, the link is copied for you to paste. Members you picked get the map under **My Maps**, and an email if they turned that on.

### See who holds a map

When a map has active links, a number appears beside **Assign** (and **Personal**). Tap it to see each link: who assigned it, who it is for, and when it was created and expires. For each link you can:

- **Copy link**: to send it again.
- **Change members**: add or take off people with an account (where the Publisher role is on).
- **Delete**: stop the link at once. Anyone using it sees **This map was taken back**.

**Assignments** in your account menu lists every link you created.

### Quick Link

**Quick Link** picks a map for you. It looks at maps near you in the open territory, and balances workload, distance and how much is done.

![Quick Link](assets/screenshots/admin_conductor_quicklink.png)

1. Tap **Quick Link** in the header.
2. Enter the publisher's name and tap **Confirm**. Your phone asks for your location.
3. The chosen map shows with a route from where you are. Tap **Share** to send the link.

### Messages

Tap **Messages** on a map to read what publishers wrote and to reply. On a computer, press ⌘ Return (Ctrl Enter on Windows) to send.

![Messages on a map](assets/screenshots/admin_conductor_messages.png)

Administrators see a count of unread messages beside the button. See [Messages and instructions](#messages-and-instructions).

---

## Administrators {#administrators}

Only administrators see the **Territory** and **Congregation** menus, **New Map**, **Personal**, and each map's **Address** menu.

### First-time setup

A new congregation opens on a short guide with four steps:

1. **Create Options**: add household types in [Household Options](#household-options).
2. **Create Territory**.
3. **Select Territory**.
4. **Create Maps**.

The **Territory** menu appears once household types exist.

### Territories

The sidebar's **Territory** menu acts on the open territory.

#### Create New

![Create a territory](assets/screenshots/create_new_territory.png)

Enter a **Territory Code** (such as T01 or W12) and a **Name**. Under **Territory Boundary (Optional)** you can draw the area: click the map to add points (3 to 25), then tap **Complete** or double-click. Tap **Save**.

#### Change Details

Edit the territory's **Name** and **Code**.

![Change Details](assets/screenshots/territory_configurations.png)

#### Change Boundary

Draw or redraw the territory's outline. A territory without one does not show in the map view of **Select Territory**.

#### Change Sequence

Drag the maps into the order publishers should work them, then tap **Save**. **Sequence** sort follows this order.

![Update Map Sequence](assets/screenshots/update_map_sequence.png)

#### Reset Status

Sets every **Done** and **Not Home** address in the territory back to **Not Done**, and clears the tries. DNC and Invalid addresses stay as they are. Use it when you start the territory again. You cannot undo it.

#### Delete Current

Deletes the territory with all its maps and links. You cannot undo it.

### Maps

#### Create a map

Tap **New Map** in the header.

![Create Map](assets/screenshots/create_new_map.png)

1. Pick the **Map Type**: **Multi-story** (floors and units) or **Single-Story** (a street of houses).
2. Enter the **Map Name**, such as "101 Garden Avenue".
3. Tap **Map Coordinates** and pick the location. Directions and Quick Link use it.
4. Scroll down to **Sequence**. Type each unit or house number and press Enter (such as 01, 02, 03 or 2, 4, 6). Publishers see them in this order.
5. For a multi-story map, set **No. of floors**.
6. Tap **Create**.

#### The Address menu

Each map's **Address** button opens the changes for that map.

![Address menu](assets/screenshots/map_configurations.png)

| Item | What it does |
|---|---|
| **Change Location** | Move the map's pin. |
| **Change Territory** | Move the map to another territory. |
| **Change Sequence** | Drag units or houses into a new order. |
| **Rename** | Change the map's name. |
| **Add Unit Nos.** / **Add Property Nos.** | Add units to every floor, or houses to a street. |
| **Add Higher Floor** / **Add Lower Floor** | Add a floor above the top or below the bottom (flats only). |
| **Remove Floors or Units** | Shows a delete button on each floor and unit; tap **Done** when finished (flats only). |
| **Reset Status** | Set the map's Done and Not Home addresses back to Not Done. |
| **Delete** | Delete the map. |

To delete one house on a street, open it and tap **Delete**. Deletes and resets cannot be undone.

### Personal links

A personal link gives one publisher a map for longer, for example to work near home.

1. Tap **Personal** on the map.
2. Pick the expiry date on the calendar.
3. Pick **Members** or type **People without an account**, tap **Confirm**, then **Share**, as in [Assign a map](#assign-a-map).

![Personal link with expiry date](assets/screenshots/personal_assign_publisher_map.png)

### Messages and instructions

In a map's **Messages**, administrators can:

- **Mark as read** (tick) an unread message.
- **Pin** one of their own messages. It becomes an instruction: marked **Pinned**, highlighted for publishers, and emailed to conductors and Read Only members within about half an hour.
- **Delete** a message once it is read.

Administrators also get an email summary of new messages about every 30 minutes, and the messages in it are marked read. New property notes, and houses added by publishers, come by email too.

### Congregation Settings {#congregation-settings}

**Congregation** → **Settings**.

![Congregation Settings](assets/screenshots/congregation_settings.png)

- **Name**: the congregation's name.
- **No. of Tries**: how many **Not Home** tries (1 to 4) before an address counts as done.
- **Default Slip Expiry Hours**: how long an **Assign** link lasts (1 to 24 hours).

!!! tip
    A shorter expiry is safer. If a link ends up in the wrong place, it stops working sooner.

### Household Options

**Congregation** → **Household Options** sets the household types publishers can pick.

![Household Options](assets/screenshots/household_options_settings.png)

Each option has:

- **Code**: a short code shown on each address, such as `en` or `cn`.
- **Description**: the full name in the picker, such as English.
- **Countable**: when ticked, addresses of this type count toward progress.
- **Default**: new addresses get this type. Exactly one option must be the default.

Drag rows to change their order in the picker. Tap **New Option** to add one, then **Save**. If you delete an option, addresses that used it switch to the default.

### People {#people}

**Congregation** → **People** manages who can open the congregation.

!!! note
    In congregations without the Publisher role, the menu shows **Manage Members** and **Add member** instead, with no groups. The steps are the same.

#### Members

The **Members** tab lists everyone with their role and groups. Search by name or email, or narrow the list with the role chips and **All groups**.

![People: Members tab](assets/screenshots/manage_users_list.png)

Tap a person to change their **Access level** or **Groups**, or to **Remove from congregation**. Removing someone also takes them off the congregation's maps and groups. A congregation must always keep at least one administrator.

![Change a member](assets/screenshots/manage_users_details.png)

#### Add a member

Tap **Add**. The person must have signed in to Ministry Mapper at least once.

![Add member](assets/screenshots/invite_users.png)

1. Under **Person**, type at least 3 letters of their name, or their full email, and pick them.
2. Choose the **Access level**: **Publisher**, **Read Only**, **Conductor** or **Admin**.
3. Pick any **Groups**, then tap **Add**. They get an email.

#### Groups

The **Groups** tab holds groups such as field service groups or a language group. A group narrows the member list when you give someone a map.

![People: Groups tab](assets/screenshots/member_groups.png)

Tap **New group**, give it a name, and pick its members. A person can be in more than one group. Deleting a group keeps its members and their maps. The bottom of the tab shows how many people are in no group.

### Generate Report

**Congregation** → **Generate Report** emails you an activity report for the past 30 days. Tap **Proceed**; it arrives shortly. Administrators also get a monthly report on the 1st of each month.

![Generate Report](assets/screenshots/generate_report.png)

### Mapper Assistant {#mapper-assistant}

!!! note
    The Mapper Assistant is turned on per congregation. If it is not in your sidebar, it is not on for yours.

The Mapper Assistant answers questions about your territories in your own words, and can make changes for you. Open it from **Mapper Assistant** in the sidebar. On a computer it opens as a panel beside the map list; ⌘⇧U (Ctrl+Shift+U on Windows) opens or closes it.

![Mapper Assistant](assets/screenshots/mapper_assistant.png)

**Ask questions**, for example:

- Which territories have not been completed in 6 months?
- Which maps have the most homes not done?
- What is free to work near me?
- Who has a map out right now?

The suggestions change with the map in view. The chip above the box, such as "Using T01 · 101 Garden Avenue", tells the assistant what you have open; tap × to leave it out.

**Ask for changes.** What the assistant can do follows your role:

- **Read Only**: questions only.
- **Conductor**: also give out or take back maps, make a Quick Link, and change home statuses.
- **Admin**: also create territories and maps, add floors and units, move, rename or place maps, and change settings, groups and roles, including adding several people at once. To add many maps, attach a CSV, TSV, TXT or JSON file (up to 300 KB) or a photo.

The assistant never deletes anything.

How changes work:

1. The assistant shows a card with exactly what will change.
2. Nothing changes until you confirm.
3. Most changes show **Undo** for 5 minutes afterwards.

Good to know:

- Names of people in your records are hidden from the AI. Names you type yourself, or that appear in notes or photos, may still be sent.
- Answers can be wrong. Open the checks under an answer to see the data it used.
- There is a daily question limit.
- Past conversations are under the clock icon. They are deleted 90 days after their last question.

---

## Settings {#settings}

Language and theme are saved on each device, so your phone and computer can differ. On the admin screens the buttons are at the bottom of the sidebar. On a map they are under **More**, and on My Maps in the account menu.

### Language

Ministry Mapper comes in 8 languages: English, Español, 中文, தமிழ், Bahasa Indonesia, B. Melayu, 日本語 and 한국어. On your first visit it follows your browser. Tap **Language** to change it.

![Select Language](assets/screenshots/language_selection_list.png)

### Theme and colours

Tap **Theme** to open **Theme Settings**.

![Theme Settings](assets/screenshots/dark_light_theme_settings.png)

- **Light**, **Dark**, or **System** to follow your device.
- **Color**: **Classic**, **Tangerine**, **Perpetuity**, **Cosmic Night** or **Mocha Mousse**.

Status colours stay the same in every theme, so a Done address always looks done.

![A map in the dark theme](assets/screenshots/dark_theme_map.png){ width="320" }

### Updates and release notes

When a new version brings something worth knowing, **What's New** opens by itself. To read past notes, tap **Updates**.

### App updates

Ministry Mapper updates itself. When a new version is ready you see **Update Available** with a **Reload** button. If you leave it, the new version loads when you come back after 30 minutes away, or when you move to another screen. It waits while you are offline, typing, or have a dialog open, so you never lose what you were doing.

### Install on your phone

You can add Ministry Mapper to your home screen like an app. It works just as well in the browser.

- **iPhone or iPad (Safari)**: tap **Share**, then **Add to Home Screen**, then **Add**.
- **Android (Chrome)**: tap the three-dot menu, then **Install app** (or **Add to Home screen**).

---

## Keyboard shortcuts

These work on a computer.

| Keys | Where | Action |
|---|---|---|
| ⌘ B / Ctrl B | Admin screens | Open or close the sidebar |
| ⌘ ⇧ U / Ctrl Shift U | Admin screens | Open or close the Mapper Assistant |
| Escape | Mapper Assistant panel | Close it |
| Enter / Shift Enter | Mapper Assistant | Send / new line |
| ⌘ Return / Ctrl Enter | Messages | Send the message |
| Enter / Backspace / Escape | Drawing a boundary | Finish / remove the last point / cancel |

---

## Troubleshooting {#troubleshooting-common-issues}

**I can't sign in.** Check the email address and password, or use **Forgot password?**. If you signed up with Google or Apple, use that button. "Too many attempts" means wait a while and try again.

**No email or code arrived.** Check your spam folder, wait a few minutes, then ask for a new one. Codes expire after a few minutes.

**I see "Your account isn't part of a congregation yet."** An administrator has not added you. See [Waiting for access](#waiting-for-access).

**My link says "This map is no longer available."** The link ran out or was deleted. Ask your conductor for a new one.

**My changes don't show for others.** Look for the 📤 badge. If it is there, your changes are waiting for a connection and will send by themselves. Keep the page open until it goes away.

**"Your session expired."** Sign in again. Changes you made offline stay on the device and are sent afterwards.

**"App update pending. Please close other open tabs to continue."** Close other Ministry Mapper tabs so the update can finish.

**Directions or Use my location don't work.** Allow location for the site in your browser or phone settings, then try again.

**I can't see a menu or button.** It may need a higher role, or be switched on per congregation. See [Roles](#understanding-user-roles).

**The app looks out of date.** Tap **Reload** on the update message, or close the tab and open it again.

Still stuck? Ask your administrator, or see the [FAQ](faq.md). To report a bug, open an issue on [GitHub](https://github.com/rimorin/ministry-mapper-v2/issues).
