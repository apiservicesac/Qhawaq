from __future__ import annotations

import msgspec

from .errors import SourceDataError


class GeoJson:
    @staticmethod
    def read[Expected](content: bytes, expected: type[Expected]) -> Expected:
        try:
            return msgspec.json.decode(content, type=expected)
        except msgspec.DecodeError as error:
            raise SourceDataError(f"Not the expected GeoJSON: {error}") from error
