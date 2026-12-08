from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeRulesPackagesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeRulesPackagesError:
    def map(self, status_code: int, content: bytes) -> DescribeRulesPackagesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_rules_packages_error_mapper: Final[ErrorMapper[DescribeRulesPackagesErrorBody]] = _DescribeRulesPackagesError()
