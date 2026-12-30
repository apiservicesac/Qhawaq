from __future__ import annotations

from datetime import datetime
from typing import Self

from dooservice_kernel.http import Response
from pydantic import Field

from .source_report import SourceReport
from .source_state import SourceState


class SourceResponse(Response):
    name: str = Field(serialization_alias="fuente")
    title: str = Field(serialization_alias="titulo")
    agency: str = Field(serialization_alias="entidad")
    state: SourceState = Field(serialization_alias="estado")
    interval_seconds: int = Field(serialization_alias="cada_segundos")
    data_time: datetime | None = Field(serialization_alias="fecha_del_dato")
    records: int = Field(serialization_alias="registros")
    last_success_at: datetime | None = Field(serialization_alias="ultima_descarga")
    last_attempt_at: datetime | None = Field(serialization_alias="ultimo_intento")
    consecutive_failures: int = Field(serialization_alias="fallas_seguidas")

    @classmethod
    def of(cls, report: SourceReport) -> Self:
        return cls(
            name=report.name,
            title=report.title,
            agency=report.agency,
            state=report.state,
            interval_seconds=report.interval_seconds,
            data_time=report.history.data_time,
            records=report.history.records,
            last_success_at=report.history.last_success_at,
            last_attempt_at=report.history.last_attempt_at,
            consecutive_failures=report.history.consecutive_failures,
        )
