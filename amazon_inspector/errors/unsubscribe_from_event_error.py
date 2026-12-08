from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UnsubscribeFromEventErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UnsubscribeFromEventError:
    def map(self, status_code: int, content: bytes) -> UnsubscribeFromEventErrorBody:
        match status_code:
            case 400 | 403 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


unsubscribe_from_event_error_mapper: Final[ErrorMapper[UnsubscribeFromEventErrorBody]] = _UnsubscribeFromEventError()
