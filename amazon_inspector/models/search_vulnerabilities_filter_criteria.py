from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SearchVulnerabilitiesFilterCriteria(SdkBaseModel):
    vulnerability_ids: list[str] = Field(alias="vulnerabilityIds")
    """The IDs for specific vulnerabilities."""


class SearchVulnerabilitiesFilterCriteriaDict(TypedDict):
    vulnerability_ids: list[str]
