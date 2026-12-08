from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ScanStatus(SdkBaseModel):
    status_code: str = Field(alias="statusCode")
    """The status code of the scan."""

    reason: str
    """The scan status. Possible return values and descriptions are: ACCESS_DENIED - Resource access policy restricting
    Amazon Inspector access. Please update the IAM policy. ACCESS_DENIED_TO_ENCRYPTION_KEY - The KMS key policy doesn't
    allow Amazon Inspector access. Update the key policy. DEEP_INSPECTION_COLLECTION_TIME_LIMIT_EXCEEDED - Amazon
    Inspector failed to extract the package inventory because the package collection time exceeding the maximum
    threshold of 15 minutes. DEEP_INSPECTION_DAILY_SSM_INVENTORY_LIMIT_EXCEEDED - The SSM agent couldn't send inventory
    to Amazon Inspector because the SSM q"""


class ScanStatusDict(TypedDict):
    status_code: str
    reason: str
