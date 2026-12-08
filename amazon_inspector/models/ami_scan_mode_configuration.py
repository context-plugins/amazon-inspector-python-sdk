from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ami_tag_filter import AmiTagFilter, AmiTagFilterDict


class AmiScanModeConfiguration(SdkBaseModel):
    scan_mode: str = Field(alias="scanMode")
    """The scan mode that determines whether all AMIs are scanned or only those matching the specified tags."""

    tags: Optional[list[AmiTagFilter]] = UNSET
    """The tag filters used to select which AMIs are scanned when using targeted scanning."""

    exclude_copied_amis: Optional[bool] = Field(default=UNSET, alias="excludeCopiedAmis")
    """Whether to exclude AMIs that are copies of other AMIs from scanning."""

    exclude_backup_dlm_amis: Optional[bool] = Field(default=UNSET, alias="excludeBackupDlmAmis")
    """Whether to exclude AMIs created by Amazon Data Lifecycle Manager (DLM) backups from scanning."""


class AmiScanModeConfigurationDict(TypedDict):
    scan_mode: str
    tags: NotRequired[list[AmiTagFilterDict]]
    exclude_copied_amis: NotRequired[bool]
    exclude_backup_dlm_amis: NotRequired[bool]
