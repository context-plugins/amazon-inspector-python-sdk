from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.internal_server_exception import InternalServerException
from ..models.throttling_exception import ThrottlingException
from ..models.validation_exception import ValidationException

BatchUpdateMemberEc2DeepInspectionStatusErrorBody: TypeAlias = (
    ValidationException | AccessDeniedException | ThrottlingException | InternalServerException | RawError
)


@dataclass(frozen=True, slots=True)
class _BatchUpdateMemberEc2DeepInspectionStatusError:
    def map(self, status_code: int, content: bytes) -> BatchUpdateMemberEc2DeepInspectionStatusErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


batch_update_member_ec2_deep_inspection_status_error_mapper: Final[
    ErrorMapper[BatchUpdateMemberEc2DeepInspectionStatusErrorBody]
] = _BatchUpdateMemberEc2DeepInspectionStatusError()
