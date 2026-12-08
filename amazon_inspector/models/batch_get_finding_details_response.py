from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .finding_detail import FindingDetail, FindingDetailDict
from .finding_details_error import FindingDetailsError, FindingDetailsErrorDict


class BatchGetFindingDetailsResponse(SdkBaseModel):
    finding_details: Optional[list[FindingDetail]] = Field(default=UNSET, alias="findingDetails")
    """A finding's vulnerability details."""

    errors: Optional[list[FindingDetailsError]] = UNSET
    """Error information for findings that details could not be returned for."""


class BatchGetFindingDetailsResponseDict(TypedDict):
    finding_details: NotRequired[list[FindingDetailDict]]
    errors: NotRequired[list[FindingDetailsErrorDict]]
