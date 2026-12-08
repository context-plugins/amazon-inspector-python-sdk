from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetInspector2FindingsApi(str, Enum):
    INSPECTOR_SERVICE_DESCRIBE_FINDINGS = "InspectorService.DescribeFindings"

    __str__ = str.__str__


XAmzTargetInspector2FindingsApiOrStr: TypeAlias = Annotated[
    XAmzTargetInspector2FindingsApi | str, open_enum_validator(XAmzTargetInspector2FindingsApi)
]
