from __future__ import annotations

from starlette.responses import Response


class KeptAnswer:
    """What a public route depends on when its answer is the same for everybody, so that
    browsers and proxies keep it and a page opened again does not spend its quota."""

    def __init__(self, *, seconds: int) -> None:
        self.header = f"public, max-age={seconds}"

    def __call__(self, response: Response) -> None:
        response.headers["Cache-Control"] = self.header
