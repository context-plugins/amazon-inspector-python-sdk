from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RemoveAttributesFromFindingsRequest(SdkBaseModel):
    finding_arns: list[str] = Field(alias="findingArns")
    """The ARNs that specify the findings that you want to remove attributes from."""

    attribute_keys: list[str] = Field(alias="attributeKeys")
    """The array of attribute keys that you want to remove from specified findings."""


class RemoveAttributesFromFindingsRequestDict(TypedDict):
    finding_arns: list[str]
    attribute_keys: list[str]
