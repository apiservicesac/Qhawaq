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

## Sources

| Source | Every | What it brings |
|---|---|---|
| `ign_boundaries` | year | Departments, provinces and districts, with their altitude and H3 cell |
| `senamhi_river_floods` | 3 hours | River floods, seven days |
| `senamhi_gullies` | 3 hours | Gully activation |
| `senamhi_wildfires` | 3 hours | Wildfire weather index |
| `senamhi_weather_warnings` | 3 hours | National weather warnings |
| `senamhi_stations` | 30 days | Weather stations |
| `igp_earthquakes` | 2 minutes | Earthquakes |
| `usgs_earthquakes` | 5 minutes | Earthquakes, used when the IGP fails three times in a row |
| `noaa_gfs` | 30 minutes | GFS forecast, seven days. Each run is downloaded once |
| `noaa_metar` | hour | Airport measurements |

Sources on the same server are visited one at a time. One that fails is tried again after a
minute, then after two, four and so on up to its own interval, and the rest carry on.
`GET /v1/sources` tells the state of each.

To add a source, extend `Source` in its module and register it in the `SourceCatalog`.

## Configuration

Copy `config.example.toml` to `data/config.toml`, or set `QHAWAQ_CONFIG` to another path.
The environment overrides any value, and a secret can come from a file:

```sh
QHAWAQ__SERVER__PORT=8080
QHAWAQ__SESSION__SECRET__FILE=/run/secrets/session
```

`qhawaq check-config` reads the configuration and reports what is wrong.
