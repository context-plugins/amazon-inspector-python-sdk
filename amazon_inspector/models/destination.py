from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Destination(SdkBaseModel):
    bucket_name: str = Field(alias="bucketName")
    """The name of the Amazon S3 bucket to export findings to."""

    key_prefix: Optional[str] = Field(default=UNSET, alias="keyPrefix")
    """The prefix that the findings will be written under."""

    kms_key_arn: str = Field(alias="kmsKeyArn")
    """The ARN of the KMS key used to encrypt data when exporting findings."""

    expected_bucket_owner: Optional[str] = Field(default=UNSET, alias="expectedBucketOwner")
    """The Amazon Web Services account ID of the expected owner of the Amazon S3 bucket. If the actual bucket owner does
    not match, the export request fails."""


class DestinationDict(TypedDict):
    bucket_name: str
    key_prefix: NotRequired[str]
    kms_key_arn: str
    expected_bucket_owner: NotRequired[str]
