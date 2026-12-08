from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ScanSbomResponse(SdkBaseModel):
    sbom: Optional[dict[str, Any]] = UNSET
    """The vulnerability report for the scanned SBOM."""


class ScanSbomResponseDict(TypedDict):
    sbom: NotRequired[dict[str, Any]]
