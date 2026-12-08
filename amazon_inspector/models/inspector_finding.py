from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .asset_attributes import AssetAttributes, AssetAttributesDict
from .attribute import Attribute, AttributeDict
from .enums.asset_type import AssetTypeOrStr
from .enums.severity import SeverityOrStr
from .inspector_service_attributes import InspectorServiceAttributes, InspectorServiceAttributesDict


class InspectorFinding(SdkBaseModel):
    arn: str
    """The ARN that specifies the finding."""

    schema_version: Optional[int] = Field(default=UNSET, alias="schemaVersion")
    """The schema version of this data type."""

    service: Optional[str] = UNSET
    """The data element is set to "Inspector"."""

    service_attributes: Optional[InspectorServiceAttributes] = Field(default=UNSET, alias="serviceAttributes")
    asset_type: Optional[AssetTypeOrStr] = Field(default=UNSET, alias="assetType")
    """The type of the host from which the finding is generated."""

    asset_attributes: Optional[AssetAttributes] = Field(default=UNSET, alias="assetAttributes")
    id: Optional[str] = UNSET
    """The ID of the finding."""

    title: Optional[str] = UNSET
    """The name of the finding."""

    description: Optional[str] = UNSET
    """The description of the finding."""

    recommendation: Optional[str] = UNSET
    """The recommendation for the finding."""

    severity: Optional[SeverityOrStr] = UNSET
    """The finding severity. Values can be set to High, Medium, Low, and Informational."""

    numeric_severity: Optional[float] = Field(default=UNSET, alias="numericSeverity")
    """The numeric value of the finding severity."""

    confidence: Optional[int] = UNSET
    """This data element is currently not used."""

    indicator_of_compromise: Optional[bool] = Field(default=UNSET, alias="indicatorOfCompromise")
    """This data element is currently not used."""

    attributes: list[Attribute]
    """The system-defined attributes for the finding."""

    user_attributes: list[Attribute] = Field(alias="userAttributes")
    """The user-defined attributes that are assigned to the finding."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The time when the finding was generated."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The time when AddAttributesToFindings is called."""


class InspectorFindingDict(TypedDict):
    arn: str
    schema_version: NotRequired[int]
    service: NotRequired[str]
    service_attributes: NotRequired[InspectorServiceAttributesDict]
    asset_type: NotRequired[AssetTypeOrStr]
    asset_attributes: NotRequired[AssetAttributesDict]
    id: NotRequired[str]
    title: NotRequired[str]
    description: NotRequired[str]
    recommendation: NotRequired[str]
    severity: NotRequired[SeverityOrStr]
    numeric_severity: NotRequired[float]
    confidence: NotRequired[int]
    indicator_of_compromise: NotRequired[bool]
    attributes: list[AttributeDict]
    user_attributes: list[AttributeDict]
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
