from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InspectorServiceAttributes(SdkBaseModel):
    schema_version: int = Field(alias="schemaVersion")
    """The schema version of this data type."""

    assessment_run_arn: Optional[str] = Field(default=UNSET, alias="assessmentRunArn")
    """The ARN of the assessment run during which the finding is generated."""

    rules_package_arn: Optional[str] = Field(default=UNSET, alias="rulesPackageArn")
    """The ARN of the rules package that is used to generate the finding."""


class InspectorServiceAttributesDict(TypedDict):
    schema_version: int
    assessment_run_arn: NotRequired[str]
    rules_package_arn: NotRequired[str]
