from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUnsubscribeFromEvent(str, Enum):
    INSPECTOR_SERVICE_UNSUBSCRIBE_FROM_EVENT = "InspectorService.UnsubscribeFromEvent"

    __str__ = str.__str__


XAmzTargetUnsubscribeFromEventOrStr: TypeAlias = Annotated[
    XAmzTargetUnsubscribeFromEvent | str, open_enum_validator(XAmzTargetUnsubscribeFromEvent)
]
