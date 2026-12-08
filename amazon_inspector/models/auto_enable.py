from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AutoEnable(SdkBaseModel):
    ec2: bool
    """Represents whether Amazon EC2 scans are automatically enabled for new members of your Amazon Inspector
    organization."""

    ecr: bool
    """Represents whether Amazon ECR scans are automatically enabled for new members of your Amazon Inspector
    organization."""

    lambda_: Optional[bool] = Field(default=UNSET, alias="lambda")
    """Represents whether Amazon Web Services Lambda standard scans are automatically enabled for new members of your
    Amazon Inspector organization."""

    lambda_code: Optional[bool] = Field(default=UNSET, alias="lambdaCode")
    """Represents whether Lambda code scans are automatically enabled for new members of your Amazon Inspector
    organization."""

    code_repository: Optional[bool] = Field(default=UNSET, alias="codeRepository")
    """Represents whether code repository scans are automatically enabled for new members of your Amazon Inspector
    organization."""

    ami: Optional[bool] = UNSET
    """Represents whether Amazon Machine Image (AMI) scans are automatically enabled for new members of your Amazon
    Inspector organization."""


class AutoEnableDict(TypedDict):
    ec2: bool
    ecr: bool
    lambda_: NotRequired[bool]
    lambda_code: NotRequired[bool]
    code_repository: NotRequired[bool]
    ami: NotRequired[bool]
