from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateExclusionsPreviewErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateExclusionsPreviewError:
    def map(self, status_code: int, content: bytes) -> CreateExclusionsPreviewErrorBody:
        match status_code:
            case 400 | 403 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_exclusions_preview_error_mapper: Final[
    ErrorMapper[CreateExclusionsPreviewErrorBody]
] = _CreateExclusionsPreviewError()
