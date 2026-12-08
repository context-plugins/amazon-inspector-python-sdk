from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .attribute import Attribute, AttributeDict


class AddAttributesToFindingsRequest(SdkBaseModel):
    finding_arns: list[str] = Field(alias="findingArns")
    """The ARNs that specify the findings that you want to assign attributes to."""

    attributes: list[Attribute]
    """The array of attributes that you want to assign to specified findings."""


class AddAttributesToFindingsRequestDict(TypedDict):
    finding_arns: list[str]
    attributes: list[AttributeDict]
