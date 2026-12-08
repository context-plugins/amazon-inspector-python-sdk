from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .severity_counts import SeverityCounts, SeverityCountsDict


class LambdaLayerAggregationResponse(SdkBaseModel):
    function_name: str = Field(alias="functionName")
    """The names of the Amazon Web Services Lambda functions associated with the layers."""

    resource_id: str = Field(alias="resourceId")
    """The Resource ID of the Amazon Web Services Lambda function layer."""

    layer_arn: str = Field(alias="layerArn")
    """The Amazon Resource Name (ARN) of the Amazon Web Services Lambda function layer."""

    account_id: str = Field(alias="accountId")
    """The account ID of the Amazon Web Services Lambda function layer."""

    severity_counts: Optional[SeverityCounts] = Field(default=UNSET, alias="severityCounts")


class LambdaLayerAggregationResponseDict(TypedDict):
    function_name: str
    resource_id: str
    layer_arn: str
    account_id: str
    severity_counts: NotRequired[SeverityCountsDict]
