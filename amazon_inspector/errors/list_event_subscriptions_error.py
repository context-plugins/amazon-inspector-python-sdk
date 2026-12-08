from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListEventSubscriptionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListEventSubscriptionsError:
    def map(self, status_code: int, content: bytes) -> ListEventSubscriptionsErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_event_subscriptions_error_mapper: Final[
    ErrorMapper[ListEventSubscriptionsErrorBody]
] = _ListEventSubscriptionsError()
