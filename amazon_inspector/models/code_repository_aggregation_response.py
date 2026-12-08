from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .severity_counts import SeverityCounts, SeverityCountsDict


class CodeRepositoryAggregationResponse(SdkBaseModel):
    project_names: str = Field(alias="projectNames")
    """The names of the projects associated with the code repository."""

    provider_type: Optional[str] = Field(default=UNSET, alias="providerType")
    """The type of repository provider for the code repository."""

    severity_counts: Optional[SeverityCounts] = Field(default=UNSET, alias="severityCounts")
    exploit_available_active_findings_count: Optional[int] = Field(
        default=UNSET, alias="exploitAvailableActiveFindingsCount"
    )
    """The number of active findings that have an exploit available for the code repository."""

    fix_available_active_findings_count: Optional[int] = Field(default=UNSET, alias="fixAvailableActiveFindingsCount")
    """The number of active findings that have a fix available for the code repository."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The Amazon Web Services account ID associated with the code repository."""

    resource_id: Optional[str] = Field(default=UNSET, alias="resourceId")
    """The resource ID of the code repository."""


class CodeRepositoryAggregationResponseDict(TypedDict):
    project_names: str
    provider_type: NotRequired[str]
    severity_counts: NotRequired[SeverityCountsDict]
    exploit_available_active_findings_count: NotRequired[int]
    fix_available_active_findings_count: NotRequired[int]
    account_id: NotRequired[str]
    resource_id: NotRequired[str]
