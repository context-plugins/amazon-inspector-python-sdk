from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_server_exception import InternalServerException
from ..models.throttling_exception import ThrottlingException
from ..models.validation_exception import ValidationException

ListCoverageErrorBody: TypeAlias = ValidationException | ThrottlingException | InternalServerException | RawError


@dataclass(frozen=True, slots=True)
class _ListCoverageError:
    def map(self, status_code: int, content: bytes) -> ListCoverageErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


list_coverage_error_mapper: Final[ErrorMapper[ListCoverageErrorBody]] = _ListCoverageError()
