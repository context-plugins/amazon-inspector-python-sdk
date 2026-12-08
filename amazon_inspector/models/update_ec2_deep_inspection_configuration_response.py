from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateEc2DeepInspectionConfigurationResponse(SdkBaseModel):
    package_paths: Optional[list[str]] = Field(default=UNSET, alias="packagePaths")
    """The current Amazon Inspector deep inspection custom paths for your account."""

    org_package_paths: Optional[list[str]] = Field(default=UNSET, alias="orgPackagePaths")
    """The current Amazon Inspector deep inspection custom paths for the organization."""

    status: Optional[str] = UNSET
    """The status of Amazon Inspector deep inspection in your account."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """An error message explaining why new Amazon Inspector deep inspection custom paths could not be added."""


class UpdateEc2DeepInspectionConfigurationResponseDict(TypedDict):
    package_paths: NotRequired[list[str]]
    org_package_paths: NotRequired[list[str]]
    status: NotRequired[str]
    error_message: NotRequired[str]
