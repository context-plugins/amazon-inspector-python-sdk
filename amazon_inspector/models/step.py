from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Step(SdkBaseModel):
    component_id: str = Field(alias="componentId")
    """The component ID."""

    component_type: str = Field(alias="componentType")
    """The component type."""

    component_arn: Optional[str] = Field(default=UNSET, alias="componentArn")
    """The component ARN. The ARN can be null and is not displayed in the Amazon Web Services console."""


class StepDict(TypedDict):
    component_id: str
    component_type: str
    component_arn: NotRequired[str]
