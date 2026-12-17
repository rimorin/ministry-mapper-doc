# Work a map

This page is for anyone recording visits: publishers on a link or with an account, and conductors and administrators on the admin screens. The screens are from a phone.

## Open a map

Tap the share link your conductor sent you. The map opens straight away, with no sign-in. Publishers with an account open maps from [My Maps](my-maps.md) instead. A link given only to accounts asks you to **Sign in** first.

![A street of houses on a phone](../assets/screenshots/publisher_assignment_screen.png){ width="320" }

- The map's name is at the top, with a countdown such as **Expires 23h 58m**.
- **Instructions** from an administrator, if any, sit under the name. Read them before you start.
- **Progress** at the bottom shows how much of the map is done.
- The bottom bar holds **Messages**, **Map View** (streets of houses only), **Filter**, **Next** (near the end), **Directions** and **More**.

A map is one of two types:

- **Single-Story**: a street of houses, shown as cards in order.
- **Multi-story**: a block of flats, shown as a grid. Each row is a floor and each column a unit.

![A block of flats on a phone](../assets/screenshots/multi_story_map.png){ width="320" }

## Read the map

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

## Record a visit

Tap an address. Pick a status, fill in the details, and tap **Save**.

![Address details](../assets/screenshots/address_status_details.png){ width="320" }

| Status | Use it when |
|---|---|
| **Not Done** | You have not called yet. Every address starts here. |
| **Done** | You spoke to someone, or the call is finished. |
| **Not Home** | Nobody answered. Pick the try number. |
| **DNC** | The householder asked not to be called. Pick the date. |
| **Invalid** | The address does not exist or cannot be worked. |

Everyone on the same map sees your change within seconds. An address someone else just changed glows briefly in its new status colour. The dialog shows who last changed the address and how long ago; tap that line for the exact date and time. **Read Only** members can open an address but cannot save.

### Not home and the number of tries

![Not Home with Number of tries](../assets/screenshots/address_not_home_status.png){ width="320" }

When you pick **Not Home**, choose **1st**, **2nd**, **3rd** or **4th** under **Number of tries**. Your congregation sets how many tries count as done (**No. of Tries** in [Settings](congregation-settings.md)). An address that reaches that number counts as done and stops showing as needing a call.

### Do not call

![DNC with Date of DNC](../assets/screenshots/address_do_not_call_status.png){ width="320" }

When you pick **DNC**, the **Date of DNC** is **Today**. Tap **Custom** to pick another date. The date lets administrators review old do-not-call addresses later.

### Household type and notes

- **Household**: tap to pick one or more types, such as English or Chinese, then **Done**. If your congregation has household types, you must pick at least one. Your administrator sets the list in [Household Options](congregation-settings.md#household-options).
- **Notes**: short notes about the property, such as "Dog in the yard" or "Gate locked". Do not write names or other personal details.

### Save a house's location

On a street of houses, each house can have its own pin, so it shows in **Map View**.

- Stand at the house and tap **Use my location**. Your phone asks for permission the first time.
- Or tap **On map**, tap where the house is, then tap **Select**.

A house without a pin shows **No pin set**. This works offline too: the phone finds your position by itself and sends the change when you are back online. Flats share one location for the whole block, so they have no pin.

## Add a house

On a street of houses, a **+** card sits at the end of the list. Use it when you find a house that is missing.

![Add property dialog](../assets/screenshots/add_more_add.png){ width="320" }

1. Tap **+**.
2. Enter the **Property Number** (for example 1, 2A or B3), and if you like the status, **Household**, pin and **Notes**.
3. Tap **Create**.

The new house goes to the end of the list, and everyone on the map sees it at once. Administrators get a daily email listing houses added this way, and only they can move one into order.

## Filter addresses

Tap **Filter** and pick statuses under **Status**, or household types under **Household**. Matching addresses stay bright and the rest grey out. The button shows how many filters are on, such as **Filter · 2**. Tap **Clear** to remove them.

![Filter addresses](../assets/screenshots/map_filter.png){ width="320" }

## Jump to the next address

Near the end of a map, the few addresses left are spread out. A **Next** button then appears in the bottom bar: once the map is 90% done, or straight away when a filter is on.

Tap **Next** to go to the next address that still needs a call. A ring marks it. Keep tapping to go through them all; after the last one it starts again from the top. The button goes away when none are left.

![Ring around the next address](../assets/screenshots/next_address_pill.png){ width="320" }

On the admin screens, the same **Next** button sits at the end of each map's row of buttons.

## Map View

On a street of houses, tap **Map View** to see each house as a pin, and **List View** to go back. Each pin shows the house number, status and household type. Tap a pin to record a visit.

![Houses as pins in Map View](../assets/screenshots/single_story_map_view_mode.png){ width="320" }

The map opens with every pin in view. After you move around, the button at the top right brings them all back.

Houses with no pin do not appear on the map. A note at the bottom, such as "3 addresses need a pin", lists them. Tap it to open the first one and [save its location](#save-a-houses-location).

## Directions

Tap **Directions** to see the map's location and a route from where you are. Choose **Walk** or **Drive**; the app remembers your choice. The buttons at the top right open the route in Google Maps or Waze.

![Directions with Walk and Drive](../assets/screenshots/map_directions.png){ width="320" }

## Messages

Tap **Messages** to read and send notes about the whole map, such as "Block B lift is broken". Type in **Enter message** and tap the send button.

![Messages on a map](../assets/screenshots/publisher_messages.png){ width="320" }

- **Instructions** an administrator pinned sit at the top. On the map, the newest two show above the addresses, with a line such as **+2 more** for the rest. Tap them to open **Messages**.
- A dot on the **Messages** button means a conductor or administrator wrote since you last looked.
- Once an administrator reads your message, it shows **Seen**.

Use **Messages** for the map, and **Notes** for one address.

## Language and theme

Tap **More** for **Language** and **Theme**. See [Settings](settings.md).

![More menu with Language and Theme](../assets/screenshots/publisher_more_menu.png){ width="320" }

## Work with a weak signal {#work-offline}

Ministry Mapper keeps working in lifts, basements and places with poor coverage. This is called Smart Sync.

- When you tap **Save**, the change is stored on your phone first and the map updates at once. The phone sends it to the server when the connection is ready.
- A 📤 badge at the top shows how many changes are still waiting. A red dot marks each address not yet sent. Both go away once everything is sent.
- A link you opened before on this phone opens without signal too. If the map takes more than a few seconds, you see the addresses and instructions saved last time. The live map replaces them when it arrives.
- [My Maps](my-maps.md) keeps its last list, so you can open your maps without signal.

Offline, **Messages**, **Directions**, **Map View** and changing the language are greyed out, because they need the server. Recording visits, **Filter**, **Next** and **Theme** still work. Admin work, such as giving out maps, needs a live connection.

## When a link ends

A share link lasts a set time. When it runs out, the page shows **Time's up for this map**. If a conductor deletes the link while you have it open, you see **This map was taken back**. Updates you already saved are kept. Ask your conductor for a new link if you need more time.
