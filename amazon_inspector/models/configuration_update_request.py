from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ami_configuration import AmiConfiguration, AmiConfigurationDict
from .ec2_configuration import Ec2Configuration, Ec2ConfigurationDict
from .ecr_configuration import EcrConfiguration, EcrConfigurationDict
from .update_configuration_inheritance import UpdateConfigurationInheritance, UpdateConfigurationInheritanceDict


class ConfigurationUpdateRequest(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The 12-digit Amazon Web Services account ID of the member account whose scan configuration you want to update.
    When specified, you must be the delegated administrator for this member account. If not specified, the operation
    updates your own configuration and propagates changes to any member accounts that have not been individually
    configured."""

    ecr_configuration: Optional[EcrConfiguration] = Field(default=UNSET, alias="ecrConfiguration")
    ec2_configuration: Optional[Ec2Configuration] = Field(default=UNSET, alias="ec2Configuration")
    ami_configuration: Optional[AmiConfiguration] = Field(default=UNSET, alias="amiConfiguration")
    update_configuration_inheritance: Optional[UpdateConfigurationInheritance] = Field(
        default=UNSET, alias="updateConfigurationInheritance"
    )


class ConfigurationUpdateRequestDict(TypedDict):
    account_id: NotRequired[str]
    ecr_configuration: NotRequired[EcrConfigurationDict]
    ec2_configuration: NotRequired[Ec2ConfigurationDict]
    ami_configuration: NotRequired[AmiConfigurationDict]
    update_configuration_inheritance: NotRequired[UpdateConfigurationInheritanceDict]
