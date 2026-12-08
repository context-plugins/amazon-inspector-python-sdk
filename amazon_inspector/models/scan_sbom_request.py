from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.output_format import OutputFormatOrStr


class ScanSbomRequest(SdkBaseModel):
    sbom: dict[str, Any]
    """The JSON file for the SBOM you want to scan. The SBOM must be in CycloneDX 1.5 format. This format limits you to
    passing 2000 components before throwing a ValidException error."""

    output_format: Optional[OutputFormatOrStr] = Field(default=UNSET, alias="outputFormat")
    """The output format for the vulnerability report."""


class ScanSbomRequestDict(TypedDict):
    sbom: dict[str, Any]
    output_format: NotRequired[OutputFormatOrStr]
