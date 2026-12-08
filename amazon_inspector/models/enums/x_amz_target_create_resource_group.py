from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateResourceGroup(str, Enum):
    INSPECTOR_SERVICE_CREATE_RESOURCE_GROUP = "InspectorService.CreateResourceGroup"

    __str__ = str.__str__


XAmzTargetCreateResourceGroupOrStr: TypeAlias = Annotated[
    XAmzTargetCreateResourceGroup | str, open_enum_validator(XAmzTargetCreateResourceGroup)
]
