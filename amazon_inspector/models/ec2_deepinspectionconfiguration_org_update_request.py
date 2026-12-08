from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Ec2DeepinspectionconfigurationOrgUpdateRequest(SdkBaseModel):
    org_package_paths: list[str] = Field(alias="orgPackagePaths")
    """The Amazon Inspector deep inspection custom paths you are adding for your organization."""


class Ec2DeepinspectionconfigurationOrgUpdateRequestDict(TypedDict):
    org_package_paths: list[str]
