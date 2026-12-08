from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListRulesPackagesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListRulesPackagesError:
    def map(self, status_code: int, content: bytes) -> ListRulesPackagesErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_rules_packages_error_mapper: Final[ErrorMapper[ListRulesPackagesErrorBody]] = _ListRulesPackagesError()
