from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Usage(SdkBaseModel):
    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The type scan."""

    total: Optional[float] = UNSET
    """The total of usage."""

    estimated_monthly_cost: Optional[float] = Field(default=UNSET, alias="estimatedMonthlyCost")
    """The estimated monthly cost of Amazon Inspector."""

    currency: Optional[str] = UNSET
    """The currency type used when calculating usage data."""

    cloud_provider: Optional[str] = Field(default=UNSET, alias="cloudProvider")
    """The cloud provider associated with the usage information."""


class UsageDict(TypedDict):
    type_: NotRequired[str]
    total: NotRequired[float]
    estimated_monthly_cost: NotRequired[float]
    currency: NotRequired[str]
    cloud_provider: NotRequired[str]
