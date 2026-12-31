from __future__ import annotations

from datetime import timedelta

import httpx2

SECONDS_BETWEEN_CHECKS = 20
SECONDS_BETWEEN_CLEANUPS = 86400
LONGEST_VISIT = timedelta(minutes=45)

FIRST_RETRY = timedelta(minutes=1)
# Past this many the wait no longer fits in a timedelta.
MOST_DOUBLINGS = 20
INTERVALS_UNTIL_LATE = 2

USER_AGENT = "Qhawaq (+https://github.com/apiservicesac/Qhawaq)"
DOWNLOAD_TIMEOUT = httpx2.Timeout(120, connect=20)

PARSING_WORKERS = 2
# A worker is replaced after this many tasks, which returns the memory the parsers keep.
PARSING_TASKS_PER_WORKER = 40

ABSENT_GEOMETRY = b"null"

SENAMHI_SERVER = "senamhi"
SENAMHI_AGENCY = "SENAMHI"
SENAMHI_PAGE = "https://idesep.senamhi.gob.pe/"
SENAMHI_ADDRESS = "https://idesep.senamhi.gob.pe/geoserver/ows"
