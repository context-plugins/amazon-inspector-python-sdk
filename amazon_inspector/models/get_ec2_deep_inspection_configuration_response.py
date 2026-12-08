from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetEc2DeepInspectionConfigurationResponse(SdkBaseModel):
    package_paths: Optional[list[str]] = Field(default=UNSET, alias="packagePaths")
    """The Amazon Inspector deep inspection custom paths for your account."""

    org_package_paths: Optional[list[str]] = Field(default=UNSET, alias="orgPackagePaths")
    """The Amazon Inspector deep inspection custom paths for your organization."""

    status: Optional[str] = UNSET
    """The activation status of Amazon Inspector deep inspection in your account."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """An error message explaining why Amazon Inspector deep inspection configurations could not be retrieved for your
    account."""


class GetEc2DeepInspectionConfigurationResponseDict(TypedDict):
    package_paths: NotRequired[list[str]]
    org_package_paths: NotRequired[list[str]]
    status: NotRequired[str]
    error_message: NotRequired[str]
