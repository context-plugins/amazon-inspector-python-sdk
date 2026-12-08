from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ValueInspector2ConnectorApi(str, Enum):
    """The connector type value to filter by."""

    CUSTOMER_MANAGED = "CUSTOMER_MANAGED"
    SERVICE_LINKED = "SERVICE_LINKED"

    __str__ = str.__str__


ValueInspector2ConnectorApiOrStr: TypeAlias = Annotated[
    ValueInspector2ConnectorApi | str, open_enum_validator(ValueInspector2ConnectorApi)
]
