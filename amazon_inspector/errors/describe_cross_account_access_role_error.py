from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeCrossAccountAccessRoleErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeCrossAccountAccessRoleError:
    def map(self, status_code: int, content: bytes) -> DescribeCrossAccountAccessRoleErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_cross_account_access_role_error_mapper: Final[
    ErrorMapper[DescribeCrossAccountAccessRoleErrorBody]
] = _DescribeCrossAccountAccessRoleError()
