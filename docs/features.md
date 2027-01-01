# Features

Ministry Mapper replaces paper territory slips. Administrators set up territories and maps, conductors give maps out, and publishers record each call on their phone. Everyone on a map sees changes within seconds.

This page is a short tour. Each item links to the [User Guide](user-guide/index.md) for the steps.

---

## In the field

![A street of houses on a phone](assets/screenshots/publisher_assignment_screen.png){ width="300" align=right }

- **No account needed.** A share link opens one map on any phone, with a countdown until it ends. [Open a map](user-guide/work-a-map.md#open-a-map)
- **Two kinds of map.** Blocks of flats show as a floor-by-unit grid; streets of houses show as cards or pins. [Read the map](user-guide/work-a-map.md#read-the-map)
- **Five statuses.** Not Done, Done, Not Home (with up to four tries), DNC (with its date) and Invalid, plus household types and notes. [Record a visit](user-guide/work-a-map.md#record-a-visit)
- **Pin a house.** Save a house's position with **Use my location**, standing at the door. [Save a house's location](user-guide/work-a-map.md#save-a-houses-location)
- **Add a missing house** from the **+** card at the end of the list. [Add a house](user-guide/work-a-map.md#add-a-house)
- **Filter** by status or household type. [Filter addresses](user-guide/work-a-map.md#filter-addresses)
- **Next** jumps to the next address that still needs a call, once a map is nearly done. [Jump to the next address](user-guide/work-a-map.md#jump-to-the-next-address)
- **Map View**, **Directions** (walk or drive, or open Google Maps or Waze) and **Messages** about the map, with pinned instructions at the top. [Map View](user-guide/work-a-map.md#map-view), [Directions](user-guide/work-a-map.md#directions), [Messages](user-guide/work-a-map.md#messages)
- **Weak signal is fine.** Updates are saved on the phone first and sent when the connection returns. A map opened before still shows without signal. [Work with a weak signal](user-guide/work-a-map.md#work-offline)

<div style="clear: both"></div>

## My Maps for publisher accounts

A publisher with an account signs in and finds every map given to them on **My Maps**, with progress, time left and who they share it with. No links to keep. An optional phone notification or email says when a new map arrives. [My Maps](user-guide/my-maps.md)

![My Maps](assets/screenshots/my_maps.png){ width="300" }

!!! note
    The Publisher role, My Maps, People with member groups, and the member picker are switched on per congregation. [Roles](user-guide/roles.md)

## For conductors

![Admin screen](assets/screenshots/admin_dashboard.png)

- **See progress at a glance.** Each map shows its Not Done and Not Home counts and a percentage. [Read the map list](user-guide/give-out-maps.md#read-the-map-list)
- **Sort** by sequence, progress or distance from you. [Sort the maps](user-guide/give-out-maps.md#sort-the-maps)
- **Map view** of the territory, with markers for progress and active links. [See maps on a map](user-guide/give-out-maps.md#see-maps-on-a-map)
- **Assign** a map to members (it appears in their My Maps) or to people without an account (you share a link). [Assign a map](user-guide/give-out-maps.md#assign-a-map)
- **Quick Link** picks a good map near you and makes the link in one step. [Quick Link](user-guide/give-out-maps.md#quick-link)
- **Follow every link**: copy it, change who has it, or stop it at once. [See who holds a map](user-guide/give-out-maps.md#see-who-holds-a-map)

## For administrators

- **Territories** with codes, names, boundaries drawn on a map, and a working order for their maps. [Territories](user-guide/territories-and-maps.md#territories)
- **Maps** for flats or houses, with a **⋯** menu to add floors and units, reorder, move, rename, reset or delete. [Change a map](user-guide/territories-and-maps.md#change-a-map)
- **Personal links** that last until a date you pick. [Personal links](user-guide/territories-and-maps.md#personal-links)
- **Messages** inbox of every map with unread messages, and **pinned instructions** that show at the top of the map. [Messages and instructions](user-guide/congregation-settings.md#messages-and-instructions)
- **Settings** for the number of Not Home tries and how long links last, and **Household Options** for the household types and which ones count. [Congregation Settings](user-guide/congregation-settings.md), [Household Options](user-guide/congregation-settings.md#household-options)
- **People**: add members, set their access level, and sort them into groups. [People](user-guide/people.md)
- **Reports**: an activity report on demand, and a monthly report by email. [Generate Report](user-guide/congregation-settings.md#generate-report)

## Mapper Assistant

Ask about your territories in your own words, or ask for a change. Nothing changes until you confirm, most changes can be undone for 5 minutes, and names in your records are hidden from the AI. [Mapper Assistant](user-guide/mapper-assistant.md)

![Mapper Assistant](assets/screenshots/mapper_assistant.png)

## Works the way you do

- **8 languages**: English, Español, 中文, தமிழ், Bahasa Indonesia, B. Melayu, 日本語 and 한국어. [Language](user-guide/settings.md#language)
- **Light, dark or system theme**, and five colour themes. [Theme and colours](user-guide/settings.md#theme-and-colours)
- **Phone or computer.** Runs in any modern browser, and can be added to the home screen. [Install on your phone](user-guide/settings.md#install-on-your-phone)
- **Always up to date.** New versions load by themselves, and What's New tells you what changed. [App updates](user-guide/settings.md#app-updates)

## Emails

Ministry Mapper sends:

- unread messages, new notes and publisher-added houses to administrators
- a monthly report, and on-demand reports, to administrators
- an invitation to people who have no account yet
- a note to people when they are given a role, and when they are given a map if they turn that on
- warnings before an unused account is turned off ([Inactive accounts](user-guide/account.md#inactive-accounts))

## Security and privacy

- Sign in with a code sent by email, a password, Google or Apple.
- Each role sees only what it needs, and the server checks every request.
- Share links end on time, and a conductor can stop one at once.
- Notes are for the property only, never personal details.

For how this is built, see [Architecture](architecture.md). For how data is handled, see the [Privacy Policy](privacy-policy.md).

## Run it yourself

Ministry Mapper is open source. Most congregations use the hosted service at [ministry-mapper.com](https://ministry-mapper.com). To host your own copy, see the [Self-hosting guide](self-hosting.md).
