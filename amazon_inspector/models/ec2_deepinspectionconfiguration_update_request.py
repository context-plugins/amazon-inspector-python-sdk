from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Ec2DeepinspectionconfigurationUpdateRequest(SdkBaseModel):
    activate_deep_inspection: Optional[bool] = Field(default=UNSET, alias="activateDeepInspection")
    """Specify TRUE to activate Amazon Inspector deep inspection in your account, or FALSE to deactivate. Member
    accounts in an organization cannot deactivate deep inspection, instead the delegated administrator for the
    organization can deactivate a member account using BatchUpdateMemberEc2DeepInspectionStatus."""

    package_paths: Optional[list[str]] = Field(default=UNSET, alias="packagePaths")
    """The Amazon Inspector deep inspection custom paths you are adding for your account."""


class Ec2DeepinspectionconfigurationUpdateRequestDict(TypedDict):
    activate_deep_inspection: NotRequired[bool]
    package_paths: NotRequired[list[str]]
