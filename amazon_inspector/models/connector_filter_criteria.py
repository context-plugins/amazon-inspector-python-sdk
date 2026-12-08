from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aws_config_connector_arn_filter import AwsConfigConnectorArnFilter, AwsConfigConnectorArnFilterDict
from .connector_arn_filter import ConnectorArnFilter, ConnectorArnFilterDict
from .connector_type_filter import ConnectorTypeFilter, ConnectorTypeFilterDict
from .provider_filter import ProviderFilter, ProviderFilterDict
from .string_filter import StringFilter, StringFilterDict


class ConnectorFilterCriteria(SdkBaseModel):
    connector_arns: Optional[list[ConnectorArnFilter]] = Field(default=UNSET, alias="connectorArns")
    """Filter by connector ARNs."""

    accounts: Optional[list[StringFilter]] = UNSET
    """Filter by Amazon Web Services account IDs."""

    aws_config_connector_arns: Optional[list[AwsConfigConnectorArnFilter]] = Field(
        default=UNSET, alias="awsConfigConnectorArns"
    )
    """Filter by Amazon Web Services Config connector ARNs."""

    connector_type: Optional[list[ConnectorTypeFilter]] = Field(default=UNSET, alias="connectorType")
    """Filter by connector type."""

    provider: Optional[list[ProviderFilter]] = UNSET
    """Filter by cloud provider."""


class ConnectorFilterCriteriaDict(TypedDict):
    connector_arns: NotRequired[list[ConnectorArnFilterDict]]
    accounts: NotRequired[list[StringFilterDict]]
    aws_config_connector_arns: NotRequired[list[AwsConfigConnectorArnFilterDict]]
    connector_type: NotRequired[list[ConnectorTypeFilterDict]]
    provider: NotRequired[list[ProviderFilterDict]]
