from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ClusterForImageFilterCriteria(SdkBaseModel):
    resource_id: str = Field(alias="resourceId")
    """The resource Id to be used in the filter criteria."""


class ClusterForImageFilterCriteriaDict(TypedDict):
    resource_id: str
