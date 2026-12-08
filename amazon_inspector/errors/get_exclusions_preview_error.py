from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetExclusionsPreviewErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetExclusionsPreviewError:
    def map(self, status_code: int, content: bytes) -> GetExclusionsPreviewErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_exclusions_preview_error_mapper: Final[ErrorMapper[GetExclusionsPreviewErrorBody]] = _GetExclusionsPreviewError()
