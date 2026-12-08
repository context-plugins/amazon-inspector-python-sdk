from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.value_inspector2_connector_api import ValueInspector2ConnectorApiOrStr


class ConnectorTypeFilter(SdkBaseModel):
    comparison: Literal["EQUALS"] = "EQUALS"
    """The comparison operator for the connector type filter."""

    value: ValueInspector2ConnectorApiOrStr
    """The connector type value to filter by."""


class ConnectorTypeFilterDict(TypedDict):
    comparison: Literal["EQUALS"]
    value: ValueInspector2ConnectorApiOrStr
