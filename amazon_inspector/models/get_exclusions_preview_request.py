from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.locale_inspector2_operations_api import LocaleInspector2OperationsApiOrStr


class GetExclusionsPreviewRequest(SdkBaseModel):
    assessment_template_arn: str = Field(alias="assessmentTemplateArn")
    """The ARN that specifies the assessment template for which the exclusions preview was requested."""

    preview_token: str = Field(alias="previewToken")
    """The unique identifier associated of the exclusions preview."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """You can use this parameter when paginating results. Set the value of this parameter to null on your first call to
    the GetExclusionsPreviewRequest action. Subsequent calls to the action fill nextToken in the request with the value
    of nextToken from the previous response to continue listing data."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """You can use this parameter to indicate the maximum number of items you want in the response. The default value is
    100. The maximum value is 500."""

    locale: Optional[LocaleInspector2OperationsApiOrStr] = UNSET
    """The locale into which you want to translate the exclusion's title, description, and recommendation."""


class GetExclusionsPreviewRequestDict(TypedDict):
    assessment_template_arn: str
    preview_token: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    locale: NotRequired[LocaleInspector2OperationsApiOrStr]
