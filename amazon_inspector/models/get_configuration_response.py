from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ami_configuration_state import AmiConfigurationState, AmiConfigurationStateDict
from .ec2_configuration_state import Ec2ConfigurationState, Ec2ConfigurationStateDict
from .ecr_configuration_state import EcrConfigurationState, EcrConfigurationStateDict


class GetConfigurationResponse(SdkBaseModel):
    ecr_configuration: Optional[EcrConfigurationState] = Field(default=UNSET, alias="ecrConfiguration")
    ec2_configuration: Optional[Ec2ConfigurationState] = Field(default=UNSET, alias="ec2Configuration")
    ami_configuration: Optional[AmiConfigurationState] = Field(default=UNSET, alias="amiConfiguration")


class GetConfigurationResponseDict(TypedDict):
    ecr_configuration: NotRequired[EcrConfigurationStateDict]
    ec2_configuration: NotRequired[Ec2ConfigurationStateDict]
    ami_configuration: NotRequired[AmiConfigurationStateDict]
