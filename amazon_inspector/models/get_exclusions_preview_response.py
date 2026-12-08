from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.preview_status import PreviewStatusOrStr
from .exclusion_preview import ExclusionPreview, ExclusionPreviewDict


class GetExclusionsPreviewResponse(SdkBaseModel):
    preview_status: PreviewStatusOrStr = Field(alias="previewStatus")
    """Specifies the status of the request to generate an exclusions preview."""

    exclusion_previews: Optional[list[ExclusionPreview]] = Field(default=UNSET, alias="exclusionPreviews")
    """Information about the exclusions included in the preview."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When a response is generated, if there is more data to be listed, this parameters is present in the response and
    contains the value to use for the nextToken parameter in a subsequent pagination request. If there is no more data
    to be listed, this parameter is set to null."""


class GetExclusionsPreviewResponseDict(TypedDict):
    preview_status: PreviewStatusOrStr
    exclusion_previews: NotRequired[list[ExclusionPreviewDict]]
    next_token: NotRequired[str]
