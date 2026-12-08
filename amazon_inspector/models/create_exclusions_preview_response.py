from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateExclusionsPreviewResponse(SdkBaseModel):
    preview_token: str = Field(alias="previewToken")
    """Specifies the unique identifier of the requested exclusions preview. You can use the unique identifier to
    retrieve the exclusions preview when running the GetExclusionsPreview API."""


class CreateExclusionsPreviewResponseDict(TypedDict):
    preview_token: str
