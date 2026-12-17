# Give out maps

Conductors and administrators work from the admin screens. Everything here is open to both, unless it says otherwise.

## Find your way around

![Admin screen on a computer](../assets/screenshots/admin_dashboard.png)

1. **Sidebar** (left): **Workspace** shows the open territory with its progress, **My Maps** and **Mapper Assistant**. Administrators also see **Messages** and the **Territory** and **Congregation** menus. Your name, **Updates**, **Theme** and **Language** are at the bottom.
2. **Header**: the territory name, list or map view, sort, **Quick Link**, and **New Map** for administrators.
3. **Map rows**: each map shows its name, **Not Done** and **Not Home** counts and a progress badge, with a row of buttons under it.

![The buttons on a map row](../assets/screenshots/map_row_buttons.png)

1. **Personal** (administrators): give one person the map until a date you pick. See [Personal links](territories-and-maps.md#personal-links).
2. **Assign**: give the map out with a link. A number beside it counts the active links. See [Assign a map](#assign-a-map).
3. **Direction**: the map's location and a route to it.
4. **Messages**: notes about the whole map. See [Messages](#messages).
5. **Filter**: highlight addresses by status or household type.
6. **⋯** (administrators): change the map's units, floors, name or location. See [Change a map](territories-and-maps.md#change-a-map).

A street of houses also has **Map View**. Near the end of a map, **Next** appears at the right. On a phone, **Map View** and **Direction** sit in the **⋯** menu, which every role then sees.

On a phone, tap the menu button at the top left to open the sidebar.

![Sidebar on a phone](../assets/screenshots/admin_sidebar_phone.png){ width="300" }

If you belong to more than one congregation, tap the congregation name at the top of the sidebar to switch.

## Choose a territory

Tap the territory name at the top of the screen, or the territory under **Workspace**. **Select Territory** lists every territory with its progress.

![Select Territory as a list](../assets/screenshots/territory_selection_list.png)

Tap the map icon to see the territories on a map, each drawn by its boundary with its progress. Tap one to open it.

![Select Territory on a map](../assets/screenshots/territory_selection_map.png)

## Read the map list

- **Not Done**: addresses nobody has called yet.
- **Not Home**: addresses where nobody answered, still under the tries limit.
- The **percentage** is how much of the map is done. Done addresses count, and so do Not Home addresses that reached the tries limit. DNC and Invalid addresses are left out, and so are household types not marked countable.

Tap any address to record a visit, as in [Record a visit](work-a-map.md#record-a-visit).

## Sort the maps

Tap the sort button (it shows the current order) and pick:

- **Sequence**: the order your administrator set. This is the default.
- **Progress**: least done first, to see what needs work.
- **Proximity**: nearest first, using your location. Each map shows its distance.

![Sort menu](../assets/screenshots/map_list_sort.png)

Your choice is kept on this device. Sorting works in list view.

## See maps on a map

Tap the map icon in the header to see every map in the territory as a marker, with its name below. Tap a marker to see its counts, then **Open** to go to that map in the list.

![Maps as markers](../assets/screenshots/admin_map_view_mode.png)

- The blue ring shows how much of the map is done.
- A green dot on top means the map has an **Assign** link.
- An orange dot below means it has a **Personal** link.
- No dots means no active links.

The **Marker Guide** at the top right explains the same marks.

## Assign a map

1. Tap **Assign** on the map.
2. Fill in **Confirm slip details**:
    - **Members**: pick people with an account. They find the map under **My Maps**.
    - **People without an account**: type names, separated by commas. You get a link to send them.
3. Tap **Confirm**.

![Confirm slip details](../assets/screenshots/assigning_publisher_map.png)

In congregations without the Publisher role, the dialog has one field, **Publishers Name**, and you always send the link yourself.

The link lasts as long as **Default Slip Expiry Hours** in congregation [Settings](congregation-settings.md).

When you pick only **Members**, the link opens only for them, after they sign in. Once you add a name under **People without an account**, anyone with the link can open it.

### Choose members

Tap **Search members** to open the member picker. The chips at the top narrow the list to a group. **Working a map** lists people who already hold maps, with how many. Tap names, then **Done**.

![Member picker filtered by group](../assets/screenshots/member_picker.png)

If a name you type under **People without an account** matches an account, the app offers **Send to their account** instead.

### Share the link

**Map link is ready** shows who has the map, when it expires, and its counts. It warns **Already assigned** if someone else holds the map.

![Map link is ready](../assets/screenshots/map_link_ready.png)

Tap **Share** to send the link through your phone's share sheet, such as WhatsApp. If your browser cannot share, the link is copied for you to paste. Members you picked get the map under **My Maps**, with a notification or an email if they turned those on.

## See who holds a map

When a map has active links, a number appears beside **Assign** (and **Personal**). Tap it to see each link: who assigned it, who it is for, and when it was created and expires. For each link you can:

- **Copy link**: to send it again.
- **Change members**: add or take off people with an account (where the Publisher role is on).
- **Delete**: stop the link at once. Anyone using it sees **This map was taken back**.

**Assignments** in your account menu lists every link you created.

## Quick Link

**Quick Link** picks a map for you. It looks at maps near you in the open territory, and balances workload, distance and how much is done.

![Quick Link](../assets/screenshots/admin_conductor_quicklink.png)

1. Tap **Quick Link** in the header.
2. Enter the publisher's name and tap **Confirm**. Your phone asks for your location.
3. The chosen map shows with a route from where you are. Tap **Share** to send the link.

## Messages

Tap **Messages** on a map to read what publishers wrote and to reply. On a computer, press Enter to send.

![Messages on a map](../assets/screenshots/admin_conductor_messages.png)

Administrators see a count of unread messages beside the button, and opening the messages marks them read. See [Messages and instructions](congregation-settings.md#messages-and-instructions).
