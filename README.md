# Ministry Mapper Documentation

Source for [doc.ministry-mapper.com](https://doc.ministry-mapper.com), the guide to Ministry Mapper. Ministry Mapper replaces paper territory cards: a congregation keeps its territories, maps and addresses in one place, and publishers record each call from their phones.

- Frontend: [ministry-mapper-v2](https://github.com/rimorin/ministry-mapper-v2) (React)
- Backend: [ministry-mapper-be](https://github.com/rimorin/ministry-mapper-be) (Go and PocketBase)

The pages describe production, frontend v2.26.0 (January 2027). The screenshots use that version or an earlier one with a made-up congregation, so they show no real people or addresses.

## Pages

| Section | Pages |
|---------|-------|
| Getting started | [Get started](docs/getting-started.md), [Features](docs/features.md) |
| Using the app | [User Guide](docs/user-guide/index.md), [FAQ](docs/faq.md) |
| Technical | [Architecture](docs/architecture.md), [Data Models](docs/data-models.md) |
| Running your own | [Deployment](docs/deployment.md), [Self-Hosting](docs/self-hosting.md), [Backend Setup](docs/backend-setup.md), [Frontend Setup](docs/frontend-setup.md) |
| Legal | [Privacy Policy](docs/privacy-policy.md), [Terms of Service](docs/terms-of-service.md) |

## Build locally

The site uses [MkDocs](https://www.mkdocs.org/) with the [Material theme](https://squidfunk.github.io/mkdocs-material/).

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install mkdocs-material
mkdocs serve   # http://127.0.0.1:8000
```

Pushing to `main` publishes the site: the `ci` workflow runs `mkdocs gh-deploy`, which builds it into the `gh-pages` branch. Don't commit the `site/` folder.

## Contributing

Open an issue or a pull request. Keep pages in plain English, check each claim against the code, and keep server addresses, tokens and other secrets out of the docs. Report app bugs in the [frontend issues](https://github.com/rimorin/ministry-mapper-v2/issues).
