from __future__ import annotations

ASSISTANT_PATH = "/mcp"
SERVER_NAME = "qhawaq"
SERVER_TITLE = "Qhawaq: climate and natural hazards of Peru"

PLACE_SOURCE = "ign_boundaries"
LONGEST_LIST = 50
LONGEST_HISTORY_DAYS = 92
MOST_EARTHQUAKES_COUNTED = 10_000

NOTICE = "Information, not an official warning. In an emergency follow SENAMHI, the IGP and INDECI."

INSTRUCTIONS = """
Qhawaq gives current data about the climate and the natural hazards of Peru, from SENAMHI, the IGP and NOAA.

How to answer with it:
- Take every figure and level from a tool. Never estimate, round up or change a hazard level.
- Always say the agency and the date of what you tell, and give the link in `source.url`.
- Tell apart three things. `status: in_force` with level 0 or an empty list: the agency gives no level there.
  `status: no_bulletin`: there is no data for that day, so say there is no data, never that there is no hazard.
  `source.state` other than `current`: the data is late, so say how old it is.
- Dates are days in Peru, but times are in UTC, five hours ahead of Peru: turn them into Peru time, so an
  earthquake at 01:30 UTC happened at 20:30 of the day before. Without a date, hazards are today's.
- Places go by their official code, the ubigeo: get it with find_places. Several places share a name, so check
  what contains each one, and ask when it is not clear which one is meant.
- Hazard scales are different: river_flood 1 to 3, gully and weather 1 to 4, wildfire 1 to 5.
  A huaico is a gully activation: kind `gully`.
- It is information and not an official warning. If somebody may be in danger, send them to INDECI and to
  the emergency numbers: 115 for civil defense, 116 for the fire brigade.
""".strip()
