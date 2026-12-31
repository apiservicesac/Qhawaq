# Qhawaq web

The map of Qhawaq: React, Vite and MapLibre, in Spanish and English.

## Run it

Start the backend first (`make start` in `backend/`). You need Node 24 and pnpm:

```sh
pnpm install
pnpm dev
```

`.env.example` lists the addresses of the API and the tiles.

To try it on a phone in the same network, serve the API and the tiles from the address of the page,
and open that port of this computer. Do it only in a network you trust.

```sh
VITE_API_URL=/ VITE_TILES_URL=/tiles pnpm dev --host
```

## Check it

```sh
pnpm check                                  # types, lint, unit tests and build
pnpm exec playwright install chromium       # once
pnpm test:e2e                               # the built map on a computer and a phone screen
```

The browser tests use the answers recorded in `e2e/answers`, so they need no backend.

`pnpm gen:api` writes the types of the API from a running backend.

## Deploy

Cloudflare Workers builds and deploys from this repository (`wrangler.jsonc`), with `frontend` as
its root directory, `pnpm build` as its build command and these build variables:

| Variable | Value |
|---|---|
| `VITE_API_URL` | Public address of the API, without a path |
| `VITE_TILES_URL` | Public address of the tiles, ending in `/tiles` |
| `VITE_GEOSERVER_URL` | Public address of GeoServer, ending in `/geoserver`, if there is one |

The build writes `_headers`, whose security policy lets the page talk only to those servers. The
API must have the origin of the site in `[cors] origins`. GitHub Actions only checks, and
`pnpm run deploy` publishes by hand.

## Folders

| Folder | Contents |
|---|---|
| `src/modules` | One folder per feature: `map`, `hazards`, `weather`, `earthquakes`, `satellite`, `place`, `zone`, `search`, `downloads`, `sources`, `developers` and `shell` |
| `src/components` | Pieces of interface that know nothing about the map |
| `src/hooks`, `src/lib`, `src/stores` | What several modules share |
| `src/locales` | Every text, by language and feature |
| `build` | What the build adds to the site: its headers |
| `e2e` | Browser tests |

The map does not know its layers: each module adds its own to the slots of `modules/map`.
