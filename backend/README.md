# Qhawaq backend

The API and the data collection, built as modules of
[dooservice-kernel](https://github.com/dooservice/kernel).

| Command | What it does |
|---|---|
| `make install` | Install the dependencies |
| `make start` | Build and start the database and the API |
| `make stop` | Stop them and keep the data |
| `make test` | Run the tests against PostGIS |
| `make check` | Lint, format, types and tests |

The API answers on `http://127.0.0.1:3100`, with its documentation at `/docs`.

## Configuration

Copy `config.example.toml` to `data/config.toml`, or set `QHAWAQ_CONFIG` to another path.
The environment overrides any value, and a secret can come from a file:

```sh
QHAWAQ__SERVER__PORT=8080
QHAWAQ__SESSION__SECRET__FILE=/run/secrets/session
```

`qhawaq check-config` reads the configuration and reports what is wrong.
