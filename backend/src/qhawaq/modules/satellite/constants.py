from __future__ import annotations

from datetime import timedelta

EONET_ADDRESS = "https://eonet.gsfc.nasa.gov/api/v3/events"
# West, north, east, south, the order this service asks for.
EONET_BOX = "-84,2,-66,-21"
REVISED_FOR = timedelta(days=60)
FIRST_READING = timedelta(days=366)

LONGEST_SEARCH_DAYS = 366
