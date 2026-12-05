# Ministry Mapper

Ministry Mapper is a free, open-source web app for door-to-door ministry. It replaces paper territory slips with maps on a phone. Everyone working a map sees each call recorded within seconds, so no one covers the same door twice.

It started in 2022 to help one congregation in Singapore. Today congregations in Singapore and Malaysia use it.

## Who it is for

- **Publishers** open a map from a link, with no account, and record each call as they go. With a publisher account, their maps wait for them under **My Maps**.
- **Conductors** give out maps, see who holds each one, and follow progress.
- **Administrators** (territory servants) set up territories and maps, manage people and settings, and get reports by email.

## What it does

- Maps for blocks of flats and streets of houses, with statuses, not-home tries, household types and notes
- Share links that end on time, and an optional **My Maps** for publisher accounts
- Progress for every map and territory, updated live
- Directions, map views, filters, and a **Next** button for the last few doors
- Updates saved on the phone when the signal is weak, and sent later
- A Mapper Assistant, where turned on, that answers questions and makes changes you confirm
- 8 languages, light and dark themes, and five colour themes

See [Features](features.md) for the full tour.

## Start here

- **[Getting Started](getting-started.md)**: sign up and find your way in.
- **[User Guide](user-guide.md)**: how to do each task, by role.
- **[Features](features.md)**: what Ministry Mapper can do.
- **[FAQ](faq.md)**: short answers to common questions.

The easiest way to use it is the hosted service at **[ministry-mapper.com](https://ministry-mapper.com)**. Sign up, then ask your congregation's administrator to add you.

## Hosting your own copy

Self-hosting takes technical skill and ongoing upkeep, so we suggest the hosted service. If you still want your own server, see the [Self-Hosting Guide](self-hosting.md) and the [Deployment Guide](deployment.md). Developers can start with the [Architecture Overview](architecture.md).

The code is on GitHub: [frontend](https://github.com/rimorin/ministry-mapper-v2) and [backend](https://github.com/rimorin/ministry-mapper-be).

## Before you start

- **Privacy.** You will record home addresses, so follow your local data laws, such as GDPR. Notes are for the property only, never personal details. See the [Privacy Policy](privacy-policy.md).
- **Internet.** Ministry Mapper works best online. Address updates made offline are sent when the connection returns; other tasks need a connection.
