from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.inspector_scan_internal_server_exception import InspectorScanInternalServerException
from ..models.inspector_scan_validation_exception import InspectorScanValidationException
from ..models.throttling_exception import ThrottlingException

ScanSbomErrorBody: TypeAlias = (
    InspectorScanValidationException
    | AccessDeniedException
    | ThrottlingException
    | InspectorScanInternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _ScanSbomError:
    def map(self, status_code: int, content: bytes) -> ScanSbomErrorBody:
        match status_code:
            case 400:
                return decode_json[InspectorScanValidationException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InspectorScanInternalServerException](content)
            case _:
                return RawError(status_code, content)


scan_sbom_error_mapper: Final[ErrorMapper[ScanSbomErrorBody]] = _ScanSbomError()
