from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .associate_configuration_request import AssociateConfigurationRequest, AssociateConfigurationRequestDict


class CodesecurityScanConfigurationBatchAssociateRequest(SdkBaseModel):
    associate_configuration_requests: list[AssociateConfigurationRequest] = Field(
        alias="associateConfigurationRequests"
    )
    """A list of code repositories to associate with the specified scan configuration."""


class CodesecurityScanConfigurationBatchAssociateRequestDict(TypedDict):
    associate_configuration_requests: list[AssociateConfigurationRequestDict]
