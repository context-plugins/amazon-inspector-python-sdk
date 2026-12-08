from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetSubscribeToEvent(str, Enum):
    INSPECTOR_SERVICE_SUBSCRIBE_TO_EVENT = "InspectorService.SubscribeToEvent"

    __str__ = str.__str__


XAmzTargetSubscribeToEventOrStr: TypeAlias = Annotated[
    XAmzTargetSubscribeToEvent | str, open_enum_validator(XAmzTargetSubscribeToEvent)
]
