from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateResourceGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateResourceGroupError:
    def map(self, status_code: int, content: bytes) -> CreateResourceGroupErrorBody:
        match status_code:
            case 400 | 403 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_resource_group_error_mapper: Final[ErrorMapper[CreateResourceGroupErrorBody]] = _CreateResourceGroupError()
