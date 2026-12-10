# Key terms

These are the words the app and this guide use, in plain English.

## Where you work

A congregation holds territories, a territory holds maps, and a map holds addresses.

![A congregation holds territories, a territory holds maps, and a map holds addresses](../assets/diagrams/terms-light.svg#only-light)
![A congregation holds territories, a territory holds maps, and a map holds addresses](../assets/diagrams/terms-dark.svg#only-dark)

- **Congregation**: your congregation's space in the app. It holds the territories, the members and the settings. One account can belong to more than one congregation.
- **Territory**: one area of your congregation's field, with a short code such as T01 and a name. It can have a boundary drawn on a map.
- **Map**: one block of flats or one street of houses. It takes the place of a paper territory slip. There are two types:
    - **Multi-story**: a block of flats, shown as a grid. Each row is a **floor** and each column a **unit**.
    - **Single-Story**: a street of houses, shown as cards in order.
- **Address**: one home on a map, either a unit in a block or a house on a street. You record each visit against an address.
- **Sequence**: the order to work in. A territory has an order for its maps, and a map has an order for its units or houses.

## What you record

- **Status**: what happened at an address. It is **Not Done**, **Done**, **Not Home**, **DNC** or **Invalid**. See [Record a visit](work-a-map.md#record-a-visit).
- **DNC**: do not call. The householder asked not to be visited.
- **Tries**: how many times nobody was home. Once an address reaches the number your congregation sets, it counts as done.
- **Household type**: who lives at an address, often by language, such as English or Chinese. The app calls each type an **option**, and administrators set the list in **Household Options**. A short code such as `cn` shows on the address.
- **Countable**: a household type that counts toward progress. Addresses of a type that is not ticked are left out.
- **Progress**: how much of a map or territory is done, as a percentage.
- **Notes**: a few words about one property, such as "Gate locked". Never write names.
- **Messages**: notes about a whole map, seen by everyone on it. An administrator can pin a message as an **instruction**, which shows at the top of the map.

### How progress is counted

Progress counts Done addresses, and Not Home addresses that have used up their tries. DNC and Invalid addresses are left out, and so are household types that are not countable.

For example, a street has 10 houses. One is DNC and 6 are Done. That is 6 done out of 9 that count, so the map shows 67%.

## How maps go out

- **Link**: a web address that opens one map. Anyone with it can work that map without an account, until it ends.
- **Assign**: give a map out for the day, to members or to people without an account. The link lasts the hours your congregation sets.
- **Personal link**: a link that lasts until a date you pick, for one person who keeps a map longer.
- **Quick Link**: picks a good map near you and makes its link in one step.
- **My Maps**: the page where a publisher with an account finds the maps given to them.

See [Give out maps](give-out-maps.md) for the steps.

## Who does what

- **Member**: an account that belongs to your congregation.
- **Role**: what a member can see and do: **Read Only**, **Conductor**, **Admin** or **Publisher**. See [Roles](roles.md).
- **Group**: a set of members, such as a field service group. Groups make it quicker to find people when you give out a map.
