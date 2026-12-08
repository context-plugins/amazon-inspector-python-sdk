from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .failed_association_result import FailedAssociationResult, FailedAssociationResultDict
from .successful_association_result import SuccessfulAssociationResult, SuccessfulAssociationResultDict


class BatchDisassociateCodeSecurityScanConfigurationResponse(SdkBaseModel):
    failed_associations: Optional[list[FailedAssociationResult]] = Field(default=UNSET, alias="failedAssociations")
    """Details of any code repositories that failed to be disassociated from the scan configuration."""

    successful_associations: Optional[list[SuccessfulAssociationResult]] = Field(
        default=UNSET, alias="successfulAssociations"
    )
    """Details of code repositories that were successfully disassociated from the scan configuration."""


class BatchDisassociateCodeSecurityScanConfigurationResponseDict(TypedDict):
    failed_associations: NotRequired[list[FailedAssociationResultDict]]
    successful_associations: NotRequired[list[SuccessfulAssociationResultDict]]
