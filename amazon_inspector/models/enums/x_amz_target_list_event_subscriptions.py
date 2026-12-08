from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListEventSubscriptions(str, Enum):
    INSPECTOR_SERVICE_LIST_EVENT_SUBSCRIPTIONS = "InspectorService.ListEventSubscriptions"

    __str__ = str.__str__


XAmzTargetListEventSubscriptionsOrStr: TypeAlias = Annotated[
    XAmzTargetListEventSubscriptions | str, open_enum_validator(XAmzTargetListEventSubscriptions)
]
