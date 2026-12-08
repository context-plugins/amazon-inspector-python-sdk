from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .number_filter import NumberFilter, NumberFilterDict
from .string_filter import StringFilter, StringFilterDict


class PackageFilter(SdkBaseModel):
    name: Optional[StringFilter] = UNSET
    version: Optional[StringFilter] = UNSET
    epoch: Optional[NumberFilter] = UNSET
    release: Optional[StringFilter] = UNSET
    architecture: Optional[StringFilter] = UNSET
    source_layer_hash: Optional[StringFilter] = Field(default=UNSET, alias="sourceLayerHash")
    source_lambda_layer_arn: Optional[StringFilter] = Field(default=UNSET, alias="sourceLambdaLayerArn")
    file_path: Optional[StringFilter] = Field(default=UNSET, alias="filePath")


class PackageFilterDict(TypedDict):
    name: NotRequired[StringFilterDict]
    version: NotRequired[StringFilterDict]
    epoch: NotRequired[NumberFilterDict]
    release: NotRequired[StringFilterDict]
    architecture: NotRequired[StringFilterDict]
    source_layer_hash: NotRequired[StringFilterDict]
    source_lambda_layer_arn: NotRequired[StringFilterDict]
    file_path: NotRequired[StringFilterDict]
