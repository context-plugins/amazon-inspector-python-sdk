from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .severity_counts import SeverityCounts, SeverityCountsDict


class LambdaFunctionAggregationResponse(SdkBaseModel):
    resource_id: str = Field(alias="resourceId")
    """The resource IDs included in the aggregation results."""

    function_name: Optional[str] = Field(default=UNSET, alias="functionName")
    """The Amazon Web Services Lambda function names included in the aggregation results."""

    runtime: Optional[str] = UNSET
    """The runtimes included in the aggregation results."""

    lambda_tags: Optional[dict[str, str]] = Field(default=UNSET, alias="lambdaTags")
    """The tags included in the aggregation results."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The ID of the Amazon Web Services account that owns the Amazon Web Services Lambda function."""

    severity_counts: Optional[SeverityCounts] = Field(default=UNSET, alias="severityCounts")
    last_modified_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedAt")
    """The date that the Amazon Web Services Lambda function included in the aggregation results was last changed."""


class LambdaFunctionAggregationResponseDict(TypedDict):
    resource_id: str
    function_name: NotRequired[str]
    runtime: NotRequired[str]
    lambda_tags: NotRequired[dict[str, str]]
    account_id: NotRequired[str]
    severity_counts: NotRequired[SeverityCountsDict]
    last_modified_at: NotRequired[RFC3339DateTime]
