from __future__ import annotations

from dooservice_kernel.errors import DomainError, UpstreamError


class SourceUnavailableError(UpstreamError):
    code = "source_unavailable"
    title = "Source Unavailable"


class SourceDataError(UpstreamError):
    code = "source_data_unexpected"
    title = "Unexpected Source Data"


class DuplicatedSourceError(DomainError):
    code = "source_duplicated"
    title = "Duplicated Source"
