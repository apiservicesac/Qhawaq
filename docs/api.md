# Qhawaq API

Open data about the climate and the natural hazards of Peru. No key is needed. The examples
use the address of a local installation, `http://127.0.0.1:3100`; the reference of every
parameter and field is at `/docs` and `/openapi.json`.

| Route | What it answers |
|---|---|
| `GET /v1/place` | Everything known of a point: place, altitude, forecast, hazards and earthquakes, each with its source |
| `GET /v1/place/timeline` | What happened in a place day by day: hazards, earthquakes, heavy rain and natural events |
| `GET /v1/places` | Departments, provinces and districts, by name, level or the place that contains them |
| `GET /v1/places/{code}` | One place by its ubigeo; `/boundary` gives its shape |
| `GET /v1/hazards` | The bulletins in force |
| `GET /v1/hazards/{kind}` | Areas of `river_flood`, `gully`, `wildfire` or `weather` that touch a zone |
| `GET /v1/hazards/{kind}/places` | Departments, provinces or districts that a hazard touches, the worst first, and how much of each |
| `GET /v1/earthquakes` | Earthquakes of the last year, by dates, zone and magnitude |
| `GET /v1/natural-events` | Floods, wildfires and other events that NASA follows in and around Peru |
| `GET /v1/airports`, `GET /v1/stations` | Last measurement of each airport, and SENAMHI's stations |
| `GET /v1/history` | Daily summary around a point, past days and forecast |
| `GET /v1/days` | The days each layer can be shown of; `/{day}` gives the weather of that day in every cell, and `/{day}/week` the rain of its seven days |
| `GET /v1/forecast/{field}` | `temperature`, `precipitation` or `wind` of the last forecast over the whole country |
| `GET /v1/downloads` | The datasets; `/{dataset}` gives one in a file |
| `GET /v1/layers` | The map layers, with their tiles and the colors of each agency |
| `GET /v1/sources` | Each source, when it was last read and whether it is late |

AI assistants have their own door, `/mcp`: see [Qhawaq for AI assistants](assistants.md).

## A point

```sh
curl 'http://127.0.0.1:3100/v1/place?latitude=-5.19&longitude=-80.63'
```

```python
import httpx

answer = httpx.get("http://127.0.0.1:3100/v1/place", params={"latitude": -5.19, "longitude": -80.63})
answer.raise_for_status()
for hazard in answer.json()["hazards"]:
    for day in hazard["days"]:
        print(hazard["kind"], day["valid_on"], day["level"], hazard["source"]["agency"])
```

```js
const answer = await fetch("http://127.0.0.1:3100/v1/place?latitude=-5.19&longitude=-80.63");
if (!answer.ok) throw new Error((await answer.json()).detail);
const { forecast } = await answer.json();
console.log(forecast.steps[0].temperature_celsius, forecast.source.agency, forecast.issued_at);
```

## A zone

A zone is a `place`, by its ubigeo of two, four or six digits, or a `box` as
`west,south,east,north` in degrees. Never both.

```sh
curl 'http://127.0.0.1:3100/v1/places?name=cusco&level=district'
curl 'http://127.0.0.1:3100/v1/hazards/river_flood?place=2001&minimum_level=3'
curl 'http://127.0.0.1:3100/v1/earthquakes?box=-78,-14,-75,-11&minimum_magnitude=4'
```

`/v1/hazards/{kind}` takes zones of up to 10 degrees by side. Areas that touch the zone come whole.

Which places a hazard touches, without downloading any shape:

```sh
curl 'http://127.0.0.1:3100/v1/hazards/gully/places?level=province&inside=20&minimum_level=4'
```

`shares` gives the percent of the place that each level covers. When `in_force` is false there
is no bulletin for that day, and an empty list says nothing about the hazard.

## Downloads

`format` is `csv`, `geojson` or `geoparquet`. `start` and `end` are days in Peru, both
included; without them it is today. A zone is a `place`, a `box` or a `polygon`, whose corners go
as `-80.6,-5.2;-80.1,-5.2;-80.3,-4.8`. Without one it is the whole country.

```sh
curl -o piura.csv 'http://127.0.0.1:3100/v1/downloads/cells?place=20&format=csv'
curl -o floods.geojson 'http://127.0.0.1:3100/v1/downloads/river_floods?box=-81,-6,-80,-5&format=geojson'
```

```python
from io import BytesIO

import geopandas
import httpx

parameters = {"place": "20", "format": "geoparquet"}
answer = httpx.get("http://127.0.0.1:3100/v1/downloads/cells", params=parameters)
answer.raise_for_status()
cells = geopandas.read_parquet(BytesIO(answer.content))
print(cells[["day", "cell", "precipitation_millimeters"]].head())
```

```js
const parameters = new URLSearchParams({ place: "20", format: "geojson" });
const answer = await fetch(`http://127.0.0.1:3100/v1/downloads/cells?${parameters}`);
if (!answer.ok) throw new Error((await answer.json()).detail);
const cells = await answer.json();
console.log(cells.features.length, cells.features[0].properties);
```

`cells` and points take up to 366 days in one file, hazard areas up to 31, and GeoJSON never
more than 31. In a CSV, `latitude` and `longitude` are a point inside each shape.

## Map tiles

Vector tiles answer at `http://127.0.0.1:3101/tiles/{source}/{z}/{x}/{y}`. `GET /v1/layers` says the
source of each layer, the name it has inside the tile and the colors its agency uses.

```js
import { Map } from "maplibre-gl";

const map = new Map({
  container: "map",
  center: [-75, -9.3],
  zoom: 5,
  style: { version: 8, sources: {}, layers: [] },
});
map.on("load", async () => {
  const layers = await (await fetch("http://127.0.0.1:3100/v1/layers")).json();
  const floods = layers.find((layer) => layer.name === "river_floods");
  const [source, query] = floods.tiles.split("?");
  map.addSource("floods", { type: "vector", tiles: [`http://127.0.0.1:3101/tiles/${source}/{z}/{x}/{y}?${query}`] });
  map.addLayer({
    id: "floods",
    type: "fill",
    source: "floods",
    "source-layer": floods.tile_layer,
    paint: {
      "fill-color": ["match", ["get", floods.column], ...floods.legend.flatMap(({ minimum, color }) => [minimum, color]), "#aaaaaa"],
      "fill-opacity": 0.7,
    },
  });
});
```

Hazards take `day` too, as in `hazards/5/9/16?kind=river_flood&day=2027-01-02`; without it they
are today's, and they go back up to a year. `relief` is a `raster-dem` source with `encoding: "terrarium"` and tiles of 256 pixels.

## QGIS and other desktop programs

With GeoServer running, add these addresses in QGIS:

| Connection | Address |
|---|---|
| WMS | `http://127.0.0.1:3102/geoserver/qhawaq/wms` |
| WFS | `http://127.0.0.1:3102/geoserver/qhawaq/ows`, version 2.0 |
| Vector tiles | `http://127.0.0.1:3101/tiles/hazards/{z}/{x}/{y}?kind=river_flood` |

WMS draws with the colors of each agency. Hazards take `time`, a day in force, and show today's
without it; earthquakes take a period, such as `2026-12-01/2026-12-31`.

## Reading the values

- A hazard level of 0 means the agency gives none there. An empty level comes with the
  agency's own words in `label`. No days at all means there is no bulletin in force: it does
  not mean that there is no hazard.
- River floods go from 1 to 3, gullies and weather warnings from 1 to 4, wildfires from 1 to 5.
- Temperatures are moved from the altitude of the model's terrain to that of the point, at
  6.5 degrees a kilometer. The rain of each step is what falls in the three hours before it.
- Moments carry their time zone. Dates are days in Peru.

This is information, not an official warning. In an emergency follow SENAMHI, the IGP and INDECI.

## Limits and errors

Each address may make 60 queries and 10 downloads a minute. Past that the answer is a 429.
Places, layers and the days of the whole country carry `Cache-Control`: keep them and they cost nothing.
Errors are problem documents (RFC 9457); `code` is stable, so programs should read that one:

```json
{"title": "Outside Peru", "status": 404, "code": "outside_peru", "detail": "Latitude 0.0, longitude 0.0 is not in Peru"}
```
