from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SubscribeToEventErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SubscribeToEventError:
    def map(self, status_code: int, content: bytes) -> SubscribeToEventErrorBody:
        match status_code:
            case 400 | 403 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


subscribe_to_event_error_mapper: Final[ErrorMapper[SubscribeToEventErrorBody]] = _SubscribeToEventError()
