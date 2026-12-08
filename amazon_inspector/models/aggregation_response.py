from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_aggregation_response import AccountAggregationResponse, AccountAggregationResponseDict
from .ami_aggregation_response import AmiAggregationResponse, AmiAggregationResponseDict
from .aws_ecr_container_aggregation_response import (
    AwsEcrContainerAggregationResponse,
    AwsEcrContainerAggregationResponseDict,
)
from .code_repository_aggregation_response import (
    CodeRepositoryAggregationResponse,
    CodeRepositoryAggregationResponseDict,
)
from .container_image_aggregation_response import (
    ContainerImageAggregationResponse,
    ContainerImageAggregationResponseDict,
)
from .ec2_instance_aggregation_response import Ec2InstanceAggregationResponse, Ec2InstanceAggregationResponseDict
from .finding_type_aggregation_response import FindingTypeAggregationResponse, FindingTypeAggregationResponseDict
from .image_layer_aggregation_response import ImageLayerAggregationResponse, ImageLayerAggregationResponseDict
from .lambda_function_aggregation_response import (
    LambdaFunctionAggregationResponse,
    LambdaFunctionAggregationResponseDict,
)
from .lambda_layer_aggregation_response import LambdaLayerAggregationResponse, LambdaLayerAggregationResponseDict
from .package_aggregation_response import PackageAggregationResponse, PackageAggregationResponseDict
from .repository_aggregation_response import RepositoryAggregationResponse, RepositoryAggregationResponseDict
from .serverless_function_aggregation_response import (
    ServerlessFunctionAggregationResponse,
    ServerlessFunctionAggregationResponseDict,
)
from .title_aggregation_response import TitleAggregationResponse, TitleAggregationResponseDict
from .vm_instance_aggregation_response import VmInstanceAggregationResponse, VmInstanceAggregationResponseDict


class AggregationResponse(SdkBaseModel):
    """Exactly one member is set."""

    account_aggregation: Optional[AccountAggregationResponse] = Field(default=UNSET, alias="accountAggregation")
    ami_aggregation: Optional[AmiAggregationResponse] = Field(default=UNSET, alias="amiAggregation")
    aws_ecr_container_aggregation: Optional[AwsEcrContainerAggregationResponse] = Field(
        default=UNSET, alias="awsEcrContainerAggregation"
    )
    ec2_instance_aggregation: Optional[Ec2InstanceAggregationResponse] = Field(
        default=UNSET, alias="ec2InstanceAggregation"
    )
    finding_type_aggregation: Optional[FindingTypeAggregationResponse] = Field(
        default=UNSET, alias="findingTypeAggregation"
    )
    image_layer_aggregation: Optional[ImageLayerAggregationResponse] = Field(
        default=UNSET, alias="imageLayerAggregation"
    )
    package_aggregation: Optional[PackageAggregationResponse] = Field(default=UNSET, alias="packageAggregation")
    repository_aggregation: Optional[RepositoryAggregationResponse] = Field(
        default=UNSET, alias="repositoryAggregation"
    )
    title_aggregation: Optional[TitleAggregationResponse] = Field(default=UNSET, alias="titleAggregation")
    lambda_layer_aggregation: Optional[LambdaLayerAggregationResponse] = Field(
        default=UNSET, alias="lambdaLayerAggregation"
    )
    lambda_function_aggregation: Optional[LambdaFunctionAggregationResponse] = Field(
        default=UNSET, alias="lambdaFunctionAggregation"
    )
    code_repository_aggregation: Optional[CodeRepositoryAggregationResponse] = Field(
        default=UNSET, alias="codeRepositoryAggregation"
    )
    vm_instance_aggregation: Optional[VmInstanceAggregationResponse] = Field(
        default=UNSET, alias="vmInstanceAggregation"
    )
    container_image_aggregation: Optional[ContainerImageAggregationResponse] = Field(
        default=UNSET, alias="containerImageAggregation"
    )
    serverless_function_aggregation: Optional[ServerlessFunctionAggregationResponse] = Field(
        default=UNSET, alias="serverlessFunctionAggregation"
    )


class AggregationResponseDict(TypedDict):
    account_aggregation: NotRequired[AccountAggregationResponseDict]
    ami_aggregation: NotRequired[AmiAggregationResponseDict]
    aws_ecr_container_aggregation: NotRequired[AwsEcrContainerAggregationResponseDict]
    ec2_instance_aggregation: NotRequired[Ec2InstanceAggregationResponseDict]
    finding_type_aggregation: NotRequired[FindingTypeAggregationResponseDict]
    image_layer_aggregation: NotRequired[ImageLayerAggregationResponseDict]
    package_aggregation: NotRequired[PackageAggregationResponseDict]
    repository_aggregation: NotRequired[RepositoryAggregationResponseDict]
    title_aggregation: NotRequired[TitleAggregationResponseDict]
    lambda_layer_aggregation: NotRequired[LambdaLayerAggregationResponseDict]
    lambda_function_aggregation: NotRequired[LambdaFunctionAggregationResponseDict]
    code_repository_aggregation: NotRequired[CodeRepositoryAggregationResponseDict]
    vm_instance_aggregation: NotRequired[VmInstanceAggregationResponseDict]
    container_image_aggregation: NotRequired[ContainerImageAggregationResponseDict]
    serverless_function_aggregation: NotRequired[ServerlessFunctionAggregationResponseDict]
