from __future__ import annotations

from dooservice_kernel.errors import NotFoundError, UnavailableError


class UnknownDatasetError(NotFoundError):
    code = "unknown_dataset"
    title = "Unknown Dataset"


class NothingToDownloadError(NotFoundError):
    code = "nothing_to_download"
    title = "Nothing To Download"


class ExportsBusyError(UnavailableError):
    code = "exports_busy"
    title = "Exports Busy"
