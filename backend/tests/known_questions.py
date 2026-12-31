from __future__ import annotations

from datetime import date, timedelta

from .known_question import KnownQuestion


class KnownQuestions:
    """Forty questions about the square Peru of `AssistedPeru`."""

    def __init__(self, today: date) -> None:
        self.today = str(today)
        self.tomorrow = str(today + timedelta(days=1))
        self.yesterday = str(today - timedelta(days=1))
        self.two_days_ago = str(today - timedelta(days=2))
        self.last_year = str(today - timedelta(days=360))

    def all(self) -> list[KnownQuestion]:
        return [
            *self.about_places(),
            *self.about_places_at_risk(),
            *self.about_one_place(),
            *self.about_a_point(),
            *self.about_earthquakes(),
            *self.about_history(),
            *self.about_sources(),
        ]

    def about_places(self) -> list[KnownQuestion]:
        tool = "find_places"
        return [
            KnownQuestion(
                "What is the ubigeo of the district of Castilla?",
                tool,
                {"name": "Castilla"},
                {"total": 1, "places.0.code": "200104", "places.0.inside": "Piura, Piura"},
            ),
            KnownQuestion(
                "How many districts are called Miraflores, and where are they?",
                tool,
                {"name": "miraflores", "level": "district"},
                {"total": 2, "places.0.inside": "Arequipa, Arequipa", "places.1.inside": "Lima, Lima"},
            ),
            KnownQuestion(
                "How many provinces does Piura have?", tool, {"level": "province", "inside": "20"}, {"total": 4}
            ),
            KnownQuestion(
                "What is the altitude of Sullana?",
                tool,
                {"name": "Sullana", "level": "district"},
                {"places.0.altitude_meters": 100},
            ),
            KnownQuestion("Is there a district called Macondo?", tool, {"name": "Macondo"}, {"total": 0, "places": []}),
        ]

    def about_places_at_risk(self) -> list[KnownQuestion]:
        tool = "places_at_risk"
        return [
            KnownQuestion(
                "Which provinces of Piura have gullies at level 4 today?",
                tool,
                {"kind": "gully", "inside": "20", "minimum_level": 4},
                {"total": 2, "places.0.name": "Sullana", "places.1.name": "Piura", "source.agency": "SENAMHI"},
            ),
            KnownQuestion(
                "How much of the province of Piura is at gully level 4 today?",
                tool,
                {"kind": "gully", "inside": "2001", "minimum_level": 4},
                {"places.0.shares.0.level": 4, "places.0.shares.0.percent": 50.0},
            ),
            KnownQuestion(
                "Which districts of the province of Piura may have huaicos today, and at what level?",
                tool,
                {"kind": "gully", "level": "district", "inside": "2001"},
                {"total": 2, "places.0.name": "Castilla", "places.0.highest_level": 4, "places.1.highest_level": 3},
            ),
            KnownQuestion(
                "Which departments have gully activation today?",
                tool,
                {"kind": "gully", "level": "department"},
                {"total": 1, "places.0.name": "Piura"},
            ),
            KnownQuestion(
                "Is there gully activation in Arequipa today?",
                tool,
                {"kind": "gully", "inside": "04"},
                {"status": "in_force", "total": 0},
            ),
            KnownQuestion(
                "Which districts may flood tomorrow at level 3?",
                tool,
                {"kind": "river_flood", "level": "district", "minimum_level": 3, "day": self.tomorrow},
                {"valid_on": self.tomorrow, "total": 1, "places.0.name": "Castilla"},
            ),
            KnownQuestion(
                "Which provinces may flood today?",
                tool,
                {"kind": "river_flood"},
                {"total": 1, "places.0.name": "Sullana", "places.0.highest_level": 1},
            ),
            KnownQuestion(
                "Where is the wildfire hazard at level 5 today?",
                tool,
                {"kind": "wildfire", "level": "department", "minimum_level": 5},
                {"total": 1, "places.0.name": "Arequipa", "source.state": "late"},
            ),
            KnownQuestion(
                "Which departments have a weather warning today?",
                tool,
                {"kind": "weather", "level": "department"},
                {"status": "no_bulletin", "total": 0},
            ),
            KnownQuestion(
                "Which provinces will have gully activation tomorrow?",
                tool,
                {"kind": "gully", "day": self.tomorrow},
                {"status": "no_bulletin", "total": 0},
            ),
        ]

    def about_one_place(self) -> list[KnownQuestion]:
        tool = "hazards_of_place"
        return [
            KnownQuestion(
                "What is the gully level in the district of Castilla today?",
                tool,
                {"code": "200104"},
                {
                    "hazards.gully.days.0.highest_level": 4,
                    "hazards.gully.days.0.shares.0.percent": 100.0,
                },
            ),
            KnownQuestion(
                "How much of Castilla may flood tomorrow, and at what level?",
                tool,
                {"code": "200104"},
                {"hazards.river_flood.days.1.highest_level": 3, "hazards.river_flood.days.1.shares.0.percent": 25.0},
            ),
            KnownQuestion(
                "Does Huancabamba have any gully hazard today?",
                tool,
                {"code": "2003"},
                {"hazards.gully.status": "in_force", "hazards.gully.days.0.highest_level": 0},
            ),
            KnownQuestion(
                "How much of Ayabaca is at gully level 2 today?",
                tool,
                {"code": "2002"},
                {"hazards.gully.days.0.highest_level": 2, "hazards.gully.days.0.shares.0.percent": 50.0},
            ),
            KnownQuestion(
                "Is there a weather warning for the department of Lima?",
                tool,
                {"code": "15"},
                {"place.name": "Lima", "hazards.weather.status": "no_bulletin"},
            ),
            KnownQuestion(
                "What is the wildfire level in the district of Miraflores, in Arequipa?",
                tool,
                {"code": "040110"},
                {"hazards.wildfire.days.0.highest_level": 5, "hazards.wildfire.source.state": "late"},
            ),
        ]

    def about_a_point(self) -> list[KnownQuestion]:
        tool = "describe_point"
        castilla = {"latitude": -5.25, "longitude": -80.5}
        lima = {"latitude": -12.05, "longitude": -77.03}
        return [
            KnownQuestion(
                "In which district is the point -5.25, -80.5?",
                tool,
                castilla,
                {"places.2.name": "Castilla", "source.name": "ign_boundaries"},
            ),
            KnownQuestion(
                "How much will it rain tomorrow in Castilla?",
                tool,
                castilla,
                {"forecast.days.1.day": self.tomorrow, "forecast.days.1.precipitation_millimeters": 12.0},
            ),
            KnownQuestion(
                "How strong will the wind be tomorrow at -12.05, -77.03?",
                tool,
                lima,
                {
                    "forecast.days.1.maximum_wind_kilometers_per_hour": 36.0,
                    "forecast.source.agency": "NOAA",
                },
            ),
            KnownQuestion(
                "What gully level is there exactly at -5.25, -80.5 today?",
                tool,
                castilla,
                {"hazards.gully.days.0.level": 4},
            ),
            KnownQuestion(
                "Has there been any earthquake near -5.25, -80.5 this month?",
                tool,
                castilla,
                {"earthquakes.count": 1, "earthquakes.strongest.magnitude": 5.1},
            ),
            KnownQuestion(
                "What was the last earthquake near -12.05, -77.03?",
                tool,
                lima,
                {"earthquakes.latest.code": "callao", "earthquakes.latest.magnitude": 4.5},
            ),
            KnownQuestion(
                "What hazards are there at -33.4, -70.6?",
                tool,
                {"latitude": -33.4, "longitude": -70.6},
                {"error": "Latitude -33.4, longitude -70.6 is not in Peru"},
            ),
        ]

    def about_earthquakes(self) -> list[KnownQuestion]:
        tool = "find_earthquakes"
        return [
            KnownQuestion("How many earthquakes were there in the last 30 days?", tool, {}, {"total": 3}),
            KnownQuestion(
                "What was the strongest earthquake of the last 30 days?",
                tool,
                {},
                {"strongest.magnitude": 6.5, "strongest.reference": "Arequipa", "source.agency": "IGP"},
            ),
            KnownQuestion(
                "What was the strongest earthquake of the last year?",
                tool,
                {"start": self.last_year},
                {"total": 4, "strongest.magnitude": 7.0, "strongest.depth_kilometers": 20},
            ),
            KnownQuestion(
                "How many earthquakes of magnitude 5 or more were there in the last 30 days?",
                tool,
                {"minimum_magnitude": 5},
                {"total": 2},
            ),
            KnownQuestion(
                "How many earthquakes had their epicenter in the department of Lima in the last 30 days?",
                tool,
                {"inside": "15"},
                {"total": 0, "strongest": None},
            ),
            KnownQuestion(
                "How deep was the last earthquake of Piura?",
                tool,
                {"inside": "20"},
                {"total": 1, "earthquakes.0.depth_kilometers": 30},
            ),
        ]

    def about_history(self) -> list[KnownQuestion]:
        tool = "daily_history"
        castilla = {"code": "200104", "start": self.two_days_ago, "end": self.yesterday}
        return [
            KnownQuestion(
                "How much did it rain in Castilla in the last two days before today?",
                tool,
                castilla,
                {"days_with_weather": 2, "total_precipitation_millimeters": 17.5},
            ),
            KnownQuestion(
                "Which was the rainiest of the last two days in Castilla?",
                tool,
                castilla,
                {"rainiest_day": self.two_days_ago},
            ),
            KnownQuestion(
                "How hot did it get in Castilla yesterday?",
                tool,
                {"code": "200104", "start": self.yesterday, "end": self.yesterday},
                {"maximum_temperature_celsius": 33.0},
            ),
            KnownQuestion(
                "How much did it rain yesterday in the district of Miraflores, in Lima?",
                tool,
                {"code": "150122", "start": self.yesterday, "end": self.yesterday},
                {
                    "archive_starts": self.two_days_ago,
                    "days_with_weather": 0,
                    "total_precipitation_millimeters": None,
                    "days": [],
                },
            ),
        ]

    def about_sources(self) -> list[KnownQuestion]:
        return [
            KnownQuestion(
                "Is the wildfire data up to date, and who publishes it?",
                "source_states",
                {},
                {"sources.senamhi_wildfires.state": "late", "sources.senamhi_wildfires.agency": "SENAMHI"},
            ),
            KnownQuestion(
                "Where does the earthquake data come from?",
                "source_states",
                {},
                {"sources.igp_earthquakes.agency": "IGP", "sources.igp_earthquakes.state": "current"},
            ),
        ]
