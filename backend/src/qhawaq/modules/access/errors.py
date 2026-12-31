from __future__ import annotations

from dooservice_kernel.errors import RateLimitedError


class QuotaExceededError(RateLimitedError):
    code = "quota_exceeded"
    title = "Quota Exceeded"
