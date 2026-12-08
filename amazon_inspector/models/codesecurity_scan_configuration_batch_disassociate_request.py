from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .disassociate_configuration_request import DisassociateConfigurationRequest, DisassociateConfigurationRequestDict


class CodesecurityScanConfigurationBatchDisassociateRequest(SdkBaseModel):
    disassociate_configuration_requests: list[DisassociateConfigurationRequest] = Field(
        alias="disassociateConfigurationRequests"
    )
    """A list of code repositories to disassociate from the specified scan configuration."""


class CodesecurityScanConfigurationBatchDisassociateRequestDict(TypedDict):
    disassociate_configuration_requests: list[DisassociateConfigurationRequestDict]
