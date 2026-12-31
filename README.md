# Qhawaq

An open map and data API for Peru's climate and natural hazards. *Qhawaq* means "the one
who watches" in Quechua.

Qhawaq collects public data from SENAMHI, IGP, NOAA and other agencies, keeps its history
and serves it through one API. It never presents its layers as official warnings: every
value carries its source, its date and a link to the original.

## Status

Under construction. The backend collects its sources on its own, keeps their history in
Parquet and serves everything through its [API](docs/api.md), to
[AI assistants](docs/assistants.md) through MCP, as vector tiles and, for programs such as
QGIS, as WMS and WFS. The web map shows it on computers and phones, in Spanish and
English. It is not on the internet yet.

## Run it

You need Docker with Compose.

```sh
cd backend
docker compose up --build --wait
```

The API answers at <http://127.0.0.1:3100>. To open the map, follow the
[README of the frontend](frontend/README.md).

## Repository

| Folder | Contents |
|---|---|
| `docs` | [Guide to the API](docs/api.md), with examples, and [how to connect an AI assistant](docs/assistants.md) |
| `frontend` | Web map, in TypeScript with React, Vite and MapLibre |
| `backend` | API and data collection, in Python on [dooservice-kernel](https://github.com/dooservice/kernel) |

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.

## License

Code under [Apache 2.0](LICENSE). Each dataset keeps the license of its source.
