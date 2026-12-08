from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PreviewAgentsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PreviewAgentsError:
    def map(self, status_code: int, content: bytes) -> PreviewAgentsErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


preview_agents_error_mapper: Final[ErrorMapper[PreviewAgentsErrorBody]] = _PreviewAgentsError()
