# Qhawaq backend

The API and the data collection, built as modules of
[dooservice-kernel](https://github.com/dooservice/kernel).

| Command | What it does |
|---|---|
| `make install` | Install the dependencies |
| `make start` | Build and start the database and the API |
| `make start-gis` | Start GeoServer as well and publish the layers in it |
| `make stop` | Stop them and keep the data |
| `make test` | Run the tests against PostGIS |
| `make check` | Lint, format, types and tests |

The API answers on `http://127.0.0.1:3100`, with its reference at `/docs`.
The [API guide](../docs/api.md) has examples in curl, Python and JavaScript.

To put it on the internet, follow [deploy](deploy/README.md): `compose.yml` in this
folder is only for development.

## Past days

The service keeps what it collects from the day it starts. To bring the days before, up to a year:

```sh
docker compose run --detach --name qhawaq-past api qhawaq collect-past 2026-01-01
docker logs --follow qhawaq-past
docker rm qhawaq-past            # once it has finished
```

It takes about an hour for a year, beside the service, and it can be repeated: it goes on with
the days that are missing.

| Data | Past days |
|---|---|
| Weather | The GFS forecast issued as each day began |
| Weather warnings | Those in force each day |
| Airport measurements | Every report, from the [Iowa Environmental Mesonet](https://mesonet.agron.iastate.edu/) |
| Earthquakes and natural events | They come by themselves, since the start of the year and for a year |
| River floods, gullies and wildfires | None: SENAMHI only publishes the current ones |

## Sources

| Source | Every | What it brings |
|---|---|---|
| `ign_boundaries` | year | Departments, provinces and districts, with their altitude and H3 cell |
| `terrain_cells` | year | Mean altitude of each H3 cell of Peru |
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

## Archive

The database holds what is in force. Everything collected stays in the folder set as
`[archive] directory`, a local folder that any tool can read:

| Folder | One file for each | Contents |
|---|---|---|
| `cells/day=` | day | Temperature, rain, wind, hazard levels and earthquakes of every H3 cell |
| `hazards/kind=/day=` | bulletin | Zones as SENAMHI drew them, in GeoParquet |
| `hazard_cells/kind=/day=` | bulletin | Highest level that touches each cell |
| `forecasts` | run | The GFS over Peru, in Zarr |
| `forecast_cells/model=/issued_on=` | run | Daily forecast of each cell |
| `earthquakes/day=`, `airport_observations/day=` | day | Rows of that day, in GeoParquet |
| `terrain` | tile | Altitudes of Peru, downloaded once |
| `tiles` | layer | Boundaries and relief, in PMTiles |

Days are Peru's. Cells are H3 at resolution 5, about 250 square kilometers. Temperatures are
moved from the altitude of the model's terrain to the mean altitude of the cell, at 6.5
degrees a kilometer. The daily rain adds the eight steps from 22:00 to 22:00. An empty value
means there is no data, and a level of 0 that the agency gives none there. Cells cover land
only, so each one also counts the earthquakes within 100 kilometers and tells the magnitude
and distance of the strongest within 300, wherever it was, under the sea too.

```sql
SELECT * FROM 'cells/*/*.parquet' WHERE day = '2026-12-31' AND cell = '858e62c3fffffff';
```

The archive is on the disk of the server: copy that folder to another machine if you cannot
afford to lose it.

## Map layers

`modules/layers/constants.py` lists the layers, each with the colors of its agency. From that
list come `GET /v1/layers`, the styles of GeoServer and its layers.

| Service | Port | What it serves |
|---|---|---|
| `tiles` | 3101 | Vector tiles of hazards, earthquakes, airports and stations from the database, and the PMTiles of boundaries and relief. It is [Martin](https://martin.maplibre.org) |
| `geoserver` | 3102 | The same layers as WMS and WFS. Optional, and the one that needs most memory, about 1 GB |

Both read the `published` schema, made of views, with the user `qhawaq_reader`, who cannot
see the tables nor write. The API creates it when it starts, with `[layers] reader_password`.

GeoServer keeps nothing: `qhawaq publish-layers` creates everything in it again. Run it after
creating its container and after changing a layer; `make start-gis` does.

To add a layer, add its view and its key in a migration and its entry in the list.

## Access

`[access]` sets how many queries and downloads an address may make in a minute, 60 and 10.
Behind a proxy, `[network] client_address_header` names the header that carries the address;
set it only when the proxy is the only way in, because anyone else could write it.

## Configuration

Copy `config.example.toml` to `data/config.toml`, or set `QHAWAQ_CONFIG` to another path.
The environment overrides any value, and a secret can come from a file:

```sh
QHAWAQ__SERVER__PORT=8080
QHAWAQ__SESSION__SECRET__FILE=/run/secrets/session
```

`qhawaq check-config` reads the configuration and reports what is wrong.
