from __future__ import annotations

from shapely import box

# The name and the area of each place, by its ubigeo.
SQUARE_PLACES = {
    "04": ("Arequipa", box(-73, -17, -71, -15)),
    "0401": ("Arequipa", box(-73, -17, -71, -15)),
    "040110": ("Miraflores", box(-73, -17, -71, -15)),
    "15": ("Lima", box(-77.5, -12.5, -76.5, -11.5)),
    "1501": ("Lima", box(-77.5, -12.5, -76.5, -11.5)),
    "150122": ("Miraflores", box(-77.5, -12.5, -76.5, -11.5)),
    "20": ("Piura", box(-81, -6, -79, -4)),
    "2001": ("Piura", box(-81, -6, -80, -5)),
    "200101": ("Piura", box(-81, -6, -80, -5.5)),
    "200104": ("Castilla", box(-81, -5.5, -80, -5)),
    "2002": ("Ayabaca", box(-80, -5, -79, -4)),
    "200201": ("Ayabaca", box(-80, -5, -79, -4)),
    "2003": ("Huancabamba", box(-80, -6, -79, -5)),
    "200301": ("Huancabamba", box(-80, -6, -79, -5)),
    "2006": ("Sullana", box(-81, -5, -80, -4)),
    "200601": ("Sullana", box(-81, -5, -80, -4)),
}
