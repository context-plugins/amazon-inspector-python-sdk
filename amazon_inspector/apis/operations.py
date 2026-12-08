from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    async_json_decoder,
    empty_response,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.add_attributes_to_findings_error import (
    AddAttributesToFindingsErrorBody,
    add_attributes_to_findings_error_mapper,
)
from ..errors.create_exclusions_preview_error import (
    CreateExclusionsPreviewErrorBody,
    create_exclusions_preview_error_mapper,
)
from ..errors.create_resource_group_error import CreateResourceGroupErrorBody, create_resource_group_error_mapper
from ..errors.describe_cross_account_access_role_error import (
    DescribeCrossAccountAccessRoleErrorBody,
    describe_cross_account_access_role_error_mapper,
)
from ..errors.describe_exclusions_error import DescribeExclusionsErrorBody, describe_exclusions_error_mapper
from ..errors.describe_resource_groups_error import (
    DescribeResourceGroupsErrorBody,
    describe_resource_groups_error_mapper,
)
from ..errors.describe_rules_packages_error import DescribeRulesPackagesErrorBody, describe_rules_packages_error_mapper
from ..errors.get_assessment_report_error import GetAssessmentReportErrorBody, get_assessment_report_error_mapper
from ..errors.get_clusters_for_image_error import GetClustersForImageErrorBody, get_clusters_for_image_error_mapper
from ..errors.get_exclusions_preview_error import GetExclusionsPreviewErrorBody, get_exclusions_preview_error_mapper
from ..errors.get_telemetry_metadata_error import GetTelemetryMetadataErrorBody, get_telemetry_metadata_error_mapper
from ..errors.list_assessment_run_agents_error import (
    ListAssessmentRunAgentsErrorBody,
    list_assessment_run_agents_error_mapper,
)
from ..errors.list_connector_scan_configurations_error import (
    ListConnectorScanConfigurationsErrorBody,
    list_connector_scan_configurations_error_mapper,
)
from ..errors.list_event_subscriptions_error import (
    ListEventSubscriptionsErrorBody,
    list_event_subscriptions_error_mapper,
)
from ..errors.list_exclusions_error import ListExclusionsErrorBody, list_exclusions_error_mapper
from ..errors.list_rules_packages_error import ListRulesPackagesErrorBody, list_rules_packages_error_mapper
from ..errors.preview_agents_error import PreviewAgentsErrorBody, preview_agents_error_mapper
from ..errors.register_cross_account_access_role_error import (
    RegisterCrossAccountAccessRoleErrorBody,
    register_cross_account_access_role_error_mapper,
)
from ..errors.remove_attributes_from_findings_error import (
    RemoveAttributesFromFindingsErrorBody,
    remove_attributes_from_findings_error_mapper,
)
from ..errors.scan_sbom_error import ScanSbomErrorBody, scan_sbom_error_mapper
from ..errors.subscribe_to_event_error import SubscribeToEventErrorBody, subscribe_to_event_error_mapper
from ..errors.unsubscribe_from_event_error import UnsubscribeFromEventErrorBody, unsubscribe_from_event_error_mapper
from ..errors.update_connector_scan_configuration_error import (
    UpdateConnectorScanConfigurationErrorBody,
    update_connector_scan_configuration_error_mapper,
)
from ..models.cluster_get_request import ClusterGetRequest, ClusterGetRequestDict
from ..models.connectorscanconfiguration_update_request import (
    ConnectorscanconfigurationUpdateRequest,
    ConnectorscanconfigurationUpdateRequestDict,
)
from ..models.connectorscanconfigurations_list_request import (
    ConnectorscanconfigurationsListRequest,
    ConnectorscanconfigurationsListRequestDict,
)
from ..models.enums.x_amz_target_add_attributes_to_findings import XAmzTargetAddAttributesToFindingsOrStr
from ..models.enums.x_amz_target_create_exclusions_preview import XAmzTargetCreateExclusionsPreviewOrStr
from ..models.enums.x_amz_target_create_resource_group import XAmzTargetCreateResourceGroupOrStr
from ..models.enums.x_amz_target_describe_cross_account_access_role import XAmzTargetDescribeCrossAccountAccessRoleOrStr
from ..models.enums.x_amz_target_describe_exclusions import XAmzTargetDescribeExclusionsOrStr
from ..models.enums.x_amz_target_describe_resource_groups import XAmzTargetDescribeResourceGroupsOrStr
from ..models.enums.x_amz_target_describe_rules_packages import XAmzTargetDescribeRulesPackagesOrStr
from ..models.enums.x_amz_target_get_assessment_report import XAmzTargetGetAssessmentReportOrStr
from ..models.enums.x_amz_target_get_exclusions_preview import XAmzTargetGetExclusionsPreviewOrStr
from ..models.enums.x_amz_target_get_telemetry_metadata import XAmzTargetGetTelemetryMetadataOrStr
from ..models.enums.x_amz_target_inspector2_operations_api import XAmzTargetInspector2OperationsApiOrStr
from ..models.enums.x_amz_target_list_assessment_run_agents import XAmzTargetListAssessmentRunAgentsOrStr
from ..models.enums.x_amz_target_list_event_subscriptions import XAmzTargetListEventSubscriptionsOrStr
from ..models.enums.x_amz_target_list_exclusions import XAmzTargetListExclusionsOrStr
from ..models.enums.x_amz_target_list_rules_packages import XAmzTargetListRulesPackagesOrStr
from ..models.enums.x_amz_target_register_cross_account_access_role import XAmzTargetRegisterCrossAccountAccessRoleOrStr
from ..models.enums.x_amz_target_remove_attributes_from_findings import XAmzTargetRemoveAttributesFromFindingsOrStr
from ..models.enums.x_amz_target_subscribe_to_event import XAmzTargetSubscribeToEventOrStr
from ..models.enums.x_amz_target_unsubscribe_from_event import XAmzTargetUnsubscribeFromEventOrStr
from ..models.get_clusters_for_image_response import GetClustersForImageResponse
from ..models.list_connector_scan_configurations_response import ListConnectorScanConfigurationsResponse
from ..models.scan_sbom_request import ScanSbomRequest, ScanSbomRequestDict
from ..models.scan_sbom_response import ScanSbomResponse
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def add_attributes_to_findings(
        self,
        x_amz_target: XAmzTargetAddAttributesToFindingsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Assigns attributes (key and value pairs) to the findings that are specified by the ARNs of the findings.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalException InvalidInputException; NoSuchEntityException
                ServiceTemporarilyUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.add_attributes_to_findings(x_amz_target, request_options=request_options))

    def create_exclusions_preview(
        self,
        x_amz_target: XAmzTargetCreateExclusionsPreviewOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Starts the generation of an exclusions preview for the specified assessment template. The exclusions preview
        lists the potential exclusions (ExclusionPreview) that Inspector can detect before it runs the assessment.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalException InvalidInputException; NoSuchEntityException;
                PreviewGenerationInProgressException ServiceTemporarilyUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.create_exclusions_preview(x_amz_target, request_options=request_options))

    def create_resource_group(
        self, x_amz_target: XAmzTargetCreateResourceGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a resource group using the specified set of tags (key and value pairs) that are used to select the
        EC2 instances to be included in an Amazon Inspector assessment target. The created resource group is then used
        to create an Amazon Inspector assessment target. For more information, see CreateAssessmentTarget.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalException InvalidInputException; LimitExceededException
                ServiceTemporarilyUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_resource_group(x_amz_target, request_options=request_options))

    def describe_cross_account_access_role(
        self,
        x_amz_target: XAmzTargetDescribeCrossAccountAccessRoleOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the IAM role that enables Amazon Inspector to access your AWS account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_cross_account_access_role(x_amz_target, request_options=request_options)
        )

    def describe_exclusions(
        self, x_amz_target: XAmzTargetDescribeExclusionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Describes the exclusions that are specified by the exclusions' ARNs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidInputException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_exclusions(x_amz_target, request_options=request_options))

    def describe_resource_groups(
        self,
        x_amz_target: XAmzTargetDescribeResourceGroupsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the resource groups that are specified by the ARNs of the resource groups.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidInputException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_resource_groups(x_amz_target, request_options=request_options))

    def describe_rules_packages(
        self, x_amz_target: XAmzTargetDescribeRulesPackagesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Describes the rules packages that are specified by the ARNs of the rules packages.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidInputException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_rules_packages(x_amz_target, request_options=request_options))

    def get_assessment_report(
        self, x_amz_target: XAmzTargetGetAssessmentReportOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Produces an assessment report that includes detailed and comprehensive results of a specified assessment run.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AssessmentRunInProgressException; InvalidInputException;
                NoSuchEntityException; UnsupportedFeatureException InternalException
                ServiceTemporarilyUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_assessment_report(x_amz_target, request_options=request_options))

    def get_clusters_for_image(
        self,
        *,
        body: ClusterGetRequest | ClusterGetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetClustersForImageResponse:
        """Returns a list of clusters and metadata associated with an image.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.get_clusters_for_image(body=body, request_options=request_options))

    def get_exclusions_preview(
        self, x_amz_target: XAmzTargetGetExclusionsPreviewOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the exclusions preview (a list of ExclusionPreview objects) specified by the preview token. You can
        obtain the preview token by running the CreateExclusionsPreview API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalException InvalidInputException; NoSuchEntityException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.get_exclusions_preview(x_amz_target, request_options=request_options))

    def get_telemetry_metadata(
        self, x_amz_target: XAmzTargetGetTelemetryMetadataOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Information about the data that is collected for the specified assessment run.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalException InvalidInputException; NoSuchEntityException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.get_telemetry_metadata(x_amz_target, request_options=request_options))

    def list_assessment_run_agents(
        self,
        x_amz_target: XAmzTargetListAssessmentRunAgentsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the agents of the assessment runs that are specified by the ARNs of the assessment runs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalException InvalidInputException; NoSuchEntityException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_assessment_run_agents(x_amz_target, request_options=request_options))

    def list_connector_scan_configurations(
        self,
        *,
        body: ConnectorscanconfigurationsListRequest | ConnectorscanconfigurationsListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListConnectorScanConfigurationsResponse:
        """Lists scan configurations for Amazon Web Services Config connectors. Results are paginated. Use the nextToken
        parameter to retrieve the next page of results.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_connector_scan_configurations(body=body, request_options=request_options)
        )

    def list_event_subscriptions(
        self,
        x_amz_target: XAmzTargetListEventSubscriptionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all the event subscriptions for the assessment template that is specified by the ARN of the assessment
        template. For more information, see SubscribeToEvent and UnsubscribeFromEvent.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalException InvalidInputException; NoSuchEntityException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_event_subscriptions(x_amz_target, request_options=request_options))

    def list_exclusions(
        self, x_amz_target: XAmzTargetListExclusionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """List exclusions that are generated by the assessment run.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalException InvalidInputException; NoSuchEntityException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_exclusions(x_amz_target, request_options=request_options))

    def list_rules_packages(
        self, x_amz_target: XAmzTargetListRulesPackagesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists all available Amazon Inspector rules packages.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalException InvalidInputException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_rules_packages(x_amz_target, request_options=request_options))

    def preview_agents(
        self,
        x_amz_target: XAmzTargetInspector2OperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Previews the agents installed on the EC2 instances that are part of the specified assessment target.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalException InvalidCrossAccountRoleException; InvalidInputException;
                NoSuchEntityException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.preview_agents(x_amz_target, request_options=request_options))

    def register_cross_account_access_role(
        self,
        x_amz_target: XAmzTargetRegisterCrossAccountAccessRoleOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Registers the IAM role that grants Amazon Inspector access to AWS Services needed to perform security
        assessments.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalException InvalidCrossAccountRoleException; InvalidInputException
                ServiceTemporarilyUnavailableException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.register_cross_account_access_role(x_amz_target, request_options=request_options)
        )

    def remove_attributes_from_findings(
        self,
        x_amz_target: XAmzTargetRemoveAttributesFromFindingsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes entire attributes (key and value pairs) from the findings that are specified by the ARNs of the
        findings where an attribute with the specified key exists.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalException InvalidInputException; NoSuchEntityException
                ServiceTemporarilyUnavailableException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.remove_attributes_from_findings(x_amz_target, request_options=request_options)
        )

    def scan_sbom(
        self,
        *,
        body: ScanSbomRequest | ScanSbomRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ScanSbomResponse:
        """Scans a provided CycloneDX 1.5 SBOM and reports on any vulnerabilities discovered in that SBOM. You can
        generate compatible SBOMs for your resources using the Amazon Inspector SBOM generator. The output of this
        action reports NVD and CVSS scores when NVD and CVSS scores are available. Because the output reports both
        scores, you might notice a discrepency between them. However, you can triage the severity of either score
        depending on the vendor of your choosing.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``InspectorScanValidationException | AccessDeniedException | ThrottlingException |
                InspectorScanInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.scan_sbom(body=body, request_options=request_options))

    def subscribe_to_event(
        self, x_amz_target: XAmzTargetSubscribeToEventOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Enables the process of sending Amazon Simple Notification Service (SNS) notifications about a specified event
        to a specified SNS topic.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalException InvalidInputException; LimitExceededException;
                NoSuchEntityException ServiceTemporarilyUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.subscribe_to_event(x_amz_target, request_options=request_options))

    def unsubscribe_from_event(
        self, x_amz_target: XAmzTargetUnsubscribeFromEventOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Disables the process of sending Amazon Simple Notification Service (SNS) notifications about a specified
        event to a specified SNS topic.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalException InvalidInputException; NoSuchEntityException
                ServiceTemporarilyUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.unsubscribe_from_event(x_amz_target, request_options=request_options))

    def update_connector_scan_configuration(
        self,
        *,
        body: ConnectorscanconfigurationUpdateRequest | ConnectorscanconfigurationUpdateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates scan configuration settings for resources associated with an Amazon Web Services Config connector.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.update_connector_scan_configuration(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def add_attributes_to_findings(
        self,
        x_amz_target: XAmzTargetAddAttributesToFindingsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Assigns attributes (key and value pairs) to the findings that are specified by the ARNs of the findings.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalException InvalidInputException; NoSuchEntityException
                ServiceTemporarilyUnavailableException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.add_attributes_to_findings(x_amz_target, request_options=request_options)
        )

    async def create_exclusions_preview(
        self,
        x_amz_target: XAmzTargetCreateExclusionsPreviewOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Starts the generation of an exclusions preview for the specified assessment template. The exclusions preview
        lists the potential exclusions (ExclusionPreview) that Inspector can detect before it runs the assessment.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalException InvalidInputException; NoSuchEntityException;
                PreviewGenerationInProgressException ServiceTemporarilyUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_exclusions_preview(x_amz_target, request_options=request_options)
        )

    async def create_resource_group(
        self,
        x_amz_target: XAmzTargetCreateResourceGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a resource group using the specified set of tags (key and value pairs) that are used to select the
        EC2 instances to be included in an Amazon Inspector assessment target. The created resource group is then used
        to create an Amazon Inspector assessment target. For more information, see CreateAssessmentTarget.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalException InvalidInputException; LimitExceededException
                ServiceTemporarilyUnavailableException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_resource_group(x_amz_target, request_options=request_options)
        )

    async def describe_cross_account_access_role(
        self,
        x_amz_target: XAmzTargetDescribeCrossAccountAccessRoleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the IAM role that enables Amazon Inspector to access your AWS account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_cross_account_access_role(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_exclusions(
        self,
        x_amz_target: XAmzTargetDescribeExclusionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the exclusions that are specified by the exclusions' ARNs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidInputException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_exclusions(x_amz_target, request_options=request_options))

    async def describe_resource_groups(
        self,
        x_amz_target: XAmzTargetDescribeResourceGroupsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the resource groups that are specified by the ARNs of the resource groups.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidInputException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_resource_groups(x_amz_target, request_options=request_options)
        )

    async def describe_rules_packages(
        self,
        x_amz_target: XAmzTargetDescribeRulesPackagesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the rules packages that are specified by the ARNs of the rules packages.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidInputException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_rules_packages(x_amz_target, request_options=request_options)
        )

    async def get_assessment_report(
        self,
        x_amz_target: XAmzTargetGetAssessmentReportOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Produces an assessment report that includes detailed and comprehensive results of a specified assessment run.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AssessmentRunInProgressException; InvalidInputException;
                NoSuchEntityException; UnsupportedFeatureException InternalException
                ServiceTemporarilyUnavailableException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_assessment_report(x_amz_target, request_options=request_options)
        )

    async def get_clusters_for_image(
        self,
        *,
        body: ClusterGetRequest | ClusterGetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetClustersForImageResponse:
        """Returns a list of clusters and metadata associated with an image.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.get_clusters_for_image(body=body, request_options=request_options))

    async def get_exclusions_preview(
        self,
        x_amz_target: XAmzTargetGetExclusionsPreviewOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the exclusions preview (a list of ExclusionPreview objects) specified by the preview token. You can
        obtain the preview token by running the CreateExclusionsPreview API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalException InvalidInputException; NoSuchEntityException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_exclusions_preview(x_amz_target, request_options=request_options)
        )

    async def get_telemetry_metadata(
        self,
        x_amz_target: XAmzTargetGetTelemetryMetadataOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Information about the data that is collected for the specified assessment run.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalException InvalidInputException; NoSuchEntityException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_telemetry_metadata(x_amz_target, request_options=request_options)
        )

    async def list_assessment_run_agents(
        self,
        x_amz_target: XAmzTargetListAssessmentRunAgentsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the agents of the assessment runs that are specified by the ARNs of the assessment runs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalException InvalidInputException; NoSuchEntityException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_assessment_run_agents(x_amz_target, request_options=request_options)
        )

    async def list_connector_scan_configurations(
        self,
        *,
        body: ConnectorscanconfigurationsListRequest | ConnectorscanconfigurationsListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListConnectorScanConfigurationsResponse:
        """Lists scan configurations for Amazon Web Services Config connectors. Results are paginated. Use the nextToken
        parameter to retrieve the next page of results.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_connector_scan_configurations(body=body, request_options=request_options)
        )

    async def list_event_subscriptions(
        self,
        x_amz_target: XAmzTargetListEventSubscriptionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all the event subscriptions for the assessment template that is specified by the ARN of the assessment
        template. For more information, see SubscribeToEvent and UnsubscribeFromEvent.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalException InvalidInputException; NoSuchEntityException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_event_subscriptions(x_amz_target, request_options=request_options)
        )

    async def list_exclusions(
        self, x_amz_target: XAmzTargetListExclusionsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """List exclusions that are generated by the assessment run.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalException InvalidInputException; NoSuchEntityException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.list_exclusions(x_amz_target, request_options=request_options))

    async def list_rules_packages(
        self,
        x_amz_target: XAmzTargetListRulesPackagesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all available Amazon Inspector rules packages.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalException InvalidInputException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_rules_packages(x_amz_target, request_options=request_options))

    async def preview_agents(
        self,
        x_amz_target: XAmzTargetInspector2OperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Previews the agents installed on the EC2 instances that are part of the specified assessment target.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalException InvalidCrossAccountRoleException; InvalidInputException;
                NoSuchEntityException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.preview_agents(x_amz_target, request_options=request_options))

    async def register_cross_account_access_role(
        self,
        x_amz_target: XAmzTargetRegisterCrossAccountAccessRoleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Registers the IAM role that grants Amazon Inspector access to AWS Services needed to perform security
        assessments.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalException InvalidCrossAccountRoleException; InvalidInputException
                ServiceTemporarilyUnavailableException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.register_cross_account_access_role(
                x_amz_target, request_options=request_options
            ),
        )

    async def remove_attributes_from_findings(
        self,
        x_amz_target: XAmzTargetRemoveAttributesFromFindingsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes entire attributes (key and value pairs) from the findings that are specified by the ARNs of the
        findings where an attribute with the specified key exists.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalException InvalidInputException; NoSuchEntityException
                ServiceTemporarilyUnavailableException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.remove_attributes_from_findings(x_amz_target, request_options=request_options)
        )

    async def scan_sbom(
        self,
        *,
        body: ScanSbomRequest | ScanSbomRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ScanSbomResponse:
        """Scans a provided CycloneDX 1.5 SBOM and reports on any vulnerabilities discovered in that SBOM. You can
        generate compatible SBOMs for your resources using the Amazon Inspector SBOM generator. The output of this
        action reports NVD and CVSS scores when NVD and CVSS scores are available. Because the output reports both
        scores, you might notice a discrepency between them. However, you can triage the severity of either score
        depending on the vendor of your choosing.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``InspectorScanValidationException | AccessDeniedException | ThrottlingException |
                InspectorScanInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.scan_sbom(body=body, request_options=request_options))

    async def subscribe_to_event(
        self, x_amz_target: XAmzTargetSubscribeToEventOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Enables the process of sending Amazon Simple Notification Service (SNS) notifications about a specified event
        to a specified SNS topic.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalException InvalidInputException; LimitExceededException;
                NoSuchEntityException ServiceTemporarilyUnavailableException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.subscribe_to_event(x_amz_target, request_options=request_options))

    async def unsubscribe_from_event(
        self,
        x_amz_target: XAmzTargetUnsubscribeFromEventOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Disables the process of sending Amazon Simple Notification Service (SNS) notifications about a specified
        event to a specified SNS topic.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalException InvalidInputException; NoSuchEntityException
                ServiceTemporarilyUnavailableException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.unsubscribe_from_event(x_amz_target, request_options=request_options)
        )

    async def update_connector_scan_configuration(
        self,
        *,
        body: ConnectorscanconfigurationUpdateRequest | ConnectorscanconfigurationUpdateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates scan configuration settings for resources associated with an Amazon Web Services Config connector.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_connector_scan_configuration(
                body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_attributes_to_findings(
        self,
        x_amz_target: XAmzTargetAddAttributesToFindingsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AddAttributesToFindingsErrorBody]:
        """Assigns attributes (key and value pairs) to the findings that are specified by the ARNs of the findings.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#AddAttributesToFindings"),
            headers=[
                param[XAmzTargetAddAttributesToFindingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=add_attributes_to_findings_error_mapper,
            request_options=request_options,
        )

    def create_exclusions_preview(
        self,
        x_amz_target: XAmzTargetCreateExclusionsPreviewOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateExclusionsPreviewErrorBody]:
        """Starts the generation of an exclusions preview for the specified assessment template. The exclusions preview
        lists the potential exclusions (ExclusionPreview) that Inspector can detect before it runs the assessment.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#CreateExclusionsPreview"),
            headers=[
                param[XAmzTargetCreateExclusionsPreviewOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_exclusions_preview_error_mapper,
            request_options=request_options,
        )

    def create_resource_group(
        self, x_amz_target: XAmzTargetCreateResourceGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateResourceGroupErrorBody]:
        """Creates a resource group using the specified set of tags (key and value pairs) that are used to select the
        EC2 instances to be included in an Amazon Inspector assessment target. The created resource group is then used
        to create an Amazon Inspector assessment target. For more information, see CreateAssessmentTarget.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#CreateResourceGroup"),
            headers=[
                param[XAmzTargetCreateResourceGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_resource_group_error_mapper,
            request_options=request_options,
        )

    def describe_cross_account_access_role(
        self,
        x_amz_target: XAmzTargetDescribeCrossAccountAccessRoleOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeCrossAccountAccessRoleErrorBody]:
        """Describes the IAM role that enables Amazon Inspector to access your AWS account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#DescribeCrossAccountAccessRole"),
            headers=[
                param[XAmzTargetDescribeCrossAccountAccessRoleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_cross_account_access_role_error_mapper,
            request_options=request_options,
        )

    def describe_exclusions(
        self, x_amz_target: XAmzTargetDescribeExclusionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeExclusionsErrorBody]:
        """Describes the exclusions that are specified by the exclusions' ARNs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#DescribeExclusions"),
            headers=[
                param[XAmzTargetDescribeExclusionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_exclusions_error_mapper,
            request_options=request_options,
        )

    def describe_resource_groups(
        self,
        x_amz_target: XAmzTargetDescribeResourceGroupsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeResourceGroupsErrorBody]:
        """Describes the resource groups that are specified by the ARNs of the resource groups.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#DescribeResourceGroups"),
            headers=[
                param[XAmzTargetDescribeResourceGroupsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_resource_groups_error_mapper,
            request_options=request_options,
        )

    def describe_rules_packages(
        self, x_amz_target: XAmzTargetDescribeRulesPackagesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeRulesPackagesErrorBody]:
        """Describes the rules packages that are specified by the ARNs of the rules packages.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#DescribeRulesPackages"),
            headers=[
                param[XAmzTargetDescribeRulesPackagesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_rules_packages_error_mapper,
            request_options=request_options,
        )

    def get_assessment_report(
        self, x_amz_target: XAmzTargetGetAssessmentReportOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetAssessmentReportErrorBody]:
        """Produces an assessment report that includes detailed and comprehensive results of a specified assessment run.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#GetAssessmentReport"),
            headers=[
                param[XAmzTargetGetAssessmentReportOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_assessment_report_error_mapper,
            request_options=request_options,
        )

    def get_clusters_for_image(
        self,
        *,
        body: ClusterGetRequest | ClusterGetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetClustersForImageResponse, GetClustersForImageErrorBody]:
        """Returns a list of clusters and metadata associated with an image.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/cluster/get"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ClusterGetRequest | ClusterGetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetClustersForImageResponse],
            error_mapper=get_clusters_for_image_error_mapper,
            request_options=request_options,
        )

    def get_exclusions_preview(
        self, x_amz_target: XAmzTargetGetExclusionsPreviewOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetExclusionsPreviewErrorBody]:
        """Retrieves the exclusions preview (a list of ExclusionPreview objects) specified by the preview token. You can
        obtain the preview token by running the CreateExclusionsPreview API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#GetExclusionsPreview"),
            headers=[
                param[XAmzTargetGetExclusionsPreviewOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_exclusions_preview_error_mapper,
            request_options=request_options,
        )

    def get_telemetry_metadata(
        self, x_amz_target: XAmzTargetGetTelemetryMetadataOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetTelemetryMetadataErrorBody]:
        """Information about the data that is collected for the specified assessment run.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#GetTelemetryMetadata"),
            headers=[
                param[XAmzTargetGetTelemetryMetadataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_telemetry_metadata_error_mapper,
            request_options=request_options,
        )

    def list_assessment_run_agents(
        self,
        x_amz_target: XAmzTargetListAssessmentRunAgentsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAssessmentRunAgentsErrorBody]:
        """Lists the agents of the assessment runs that are specified by the ARNs of the assessment runs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#ListAssessmentRunAgents"),
            headers=[
                param[XAmzTargetListAssessmentRunAgentsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_assessment_run_agents_error_mapper,
            request_options=request_options,
        )

    def list_connector_scan_configurations(
        self,
        *,
        body: ConnectorscanconfigurationsListRequest | ConnectorscanconfigurationsListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListConnectorScanConfigurationsResponse, ListConnectorScanConfigurationsErrorBody]:
        """Lists scan configurations for Amazon Web Services Config connectors. Results are paginated. Use the nextToken
        parameter to retrieve the next page of results.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/connectorscanconfigurations/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ConnectorscanconfigurationsListRequest | ConnectorscanconfigurationsListRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListConnectorScanConfigurationsResponse],
            error_mapper=list_connector_scan_configurations_error_mapper,
            request_options=request_options,
        )

    def list_event_subscriptions(
        self,
        x_amz_target: XAmzTargetListEventSubscriptionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListEventSubscriptionsErrorBody]:
        """Lists all the event subscriptions for the assessment template that is specified by the ARN of the assessment
        template. For more information, see SubscribeToEvent and UnsubscribeFromEvent.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#ListEventSubscriptions"),
            headers=[
                param[XAmzTargetListEventSubscriptionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_event_subscriptions_error_mapper,
            request_options=request_options,
        )

    def list_exclusions(
        self, x_amz_target: XAmzTargetListExclusionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListExclusionsErrorBody]:
        """List exclusions that are generated by the assessment run.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#ListExclusions"),
            headers=[
                param[XAmzTargetListExclusionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_exclusions_error_mapper,
            request_options=request_options,
        )

    def list_rules_packages(
        self, x_amz_target: XAmzTargetListRulesPackagesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListRulesPackagesErrorBody]:
        """Lists all available Amazon Inspector rules packages.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#ListRulesPackages"),
            headers=[
                param[XAmzTargetListRulesPackagesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_rules_packages_error_mapper,
            request_options=request_options,
        )

    def preview_agents(
        self,
        x_amz_target: XAmzTargetInspector2OperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PreviewAgentsErrorBody]:
        """Previews the agents installed on the EC2 instances that are part of the specified assessment target.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#PreviewAgents"),
            headers=[
                param[XAmzTargetInspector2OperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=preview_agents_error_mapper,
            request_options=request_options,
        )

    def register_cross_account_access_role(
        self,
        x_amz_target: XAmzTargetRegisterCrossAccountAccessRoleOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RegisterCrossAccountAccessRoleErrorBody]:
        """Registers the IAM role that grants Amazon Inspector access to AWS Services needed to perform security
        assessments.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#RegisterCrossAccountAccessRole"),
            headers=[
                param[XAmzTargetRegisterCrossAccountAccessRoleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=register_cross_account_access_role_error_mapper,
            request_options=request_options,
        )

    def remove_attributes_from_findings(
        self,
        x_amz_target: XAmzTargetRemoveAttributesFromFindingsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RemoveAttributesFromFindingsErrorBody]:
        """Removes entire attributes (key and value pairs) from the findings that are specified by the ARNs of the
        findings where an attribute with the specified key exists.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#RemoveAttributesFromFindings"),
            headers=[
                param[XAmzTargetRemoveAttributesFromFindingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=remove_attributes_from_findings_error_mapper,
            request_options=request_options,
        )

    def scan_sbom(
        self,
        *,
        body: ScanSbomRequest | ScanSbomRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ScanSbomResponse, ScanSbomErrorBody]:
        """Scans a provided CycloneDX 1.5 SBOM and reports on any vulnerabilities discovered in that SBOM. You can
        generate compatible SBOMs for your resources using the Amazon Inspector SBOM generator. The output of this
        action reports NVD and CVSS scores when NVD and CVSS scores are available. Because the output reports both
        scores, you might notice a discrepency between them. However, you can triage the severity of either score
        depending on the vendor of your choosing.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/scan/sbom"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ScanSbomRequest | ScanSbomRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ScanSbomResponse],
            error_mapper=scan_sbom_error_mapper,
            request_options=request_options,
        )

    def subscribe_to_event(
        self, x_amz_target: XAmzTargetSubscribeToEventOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, SubscribeToEventErrorBody]:
        """Enables the process of sending Amazon Simple Notification Service (SNS) notifications about a specified event
        to a specified SNS topic.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#SubscribeToEvent"),
            headers=[
                param[XAmzTargetSubscribeToEventOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=subscribe_to_event_error_mapper,
            request_options=request_options,
        )

    def unsubscribe_from_event(
        self, x_amz_target: XAmzTargetUnsubscribeFromEventOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UnsubscribeFromEventErrorBody]:
        """Disables the process of sending Amazon Simple Notification Service (SNS) notifications about a specified
        event to a specified SNS topic.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#UnsubscribeFromEvent"),
            headers=[
                param[XAmzTargetUnsubscribeFromEventOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=unsubscribe_from_event_error_mapper,
            request_options=request_options,
        )

    def update_connector_scan_configuration(
        self,
        *,
        body: ConnectorscanconfigurationUpdateRequest | ConnectorscanconfigurationUpdateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateConnectorScanConfigurationErrorBody]:
        """Updates scan configuration settings for resources associated with an Amazon Web Services Config connector.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/connectorscanconfiguration/update"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                ConnectorscanconfigurationUpdateRequest | ConnectorscanconfigurationUpdateRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_connector_scan_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_attributes_to_findings(
        self,
        x_amz_target: XAmzTargetAddAttributesToFindingsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AddAttributesToFindingsErrorBody]:
        """Assigns attributes (key and value pairs) to the findings that are specified by the ARNs of the findings.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#AddAttributesToFindings"),
            headers=[
                param[XAmzTargetAddAttributesToFindingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=add_attributes_to_findings_error_mapper,
            request_options=request_options,
        )

    async def create_exclusions_preview(
        self,
        x_amz_target: XAmzTargetCreateExclusionsPreviewOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateExclusionsPreviewErrorBody]:
        """Starts the generation of an exclusions preview for the specified assessment template. The exclusions preview
        lists the potential exclusions (ExclusionPreview) that Inspector can detect before it runs the assessment.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#CreateExclusionsPreview"),
            headers=[
                param[XAmzTargetCreateExclusionsPreviewOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_exclusions_preview_error_mapper,
            request_options=request_options,
        )

    async def create_resource_group(
        self,
        x_amz_target: XAmzTargetCreateResourceGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateResourceGroupErrorBody]:
        """Creates a resource group using the specified set of tags (key and value pairs) that are used to select the
        EC2 instances to be included in an Amazon Inspector assessment target. The created resource group is then used
        to create an Amazon Inspector assessment target. For more information, see CreateAssessmentTarget.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#CreateResourceGroup"),
            headers=[
                param[XAmzTargetCreateResourceGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_resource_group_error_mapper,
            request_options=request_options,
        )

    async def describe_cross_account_access_role(
        self,
        x_amz_target: XAmzTargetDescribeCrossAccountAccessRoleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeCrossAccountAccessRoleErrorBody]:
        """Describes the IAM role that enables Amazon Inspector to access your AWS account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#DescribeCrossAccountAccessRole"),
            headers=[
                param[XAmzTargetDescribeCrossAccountAccessRoleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_cross_account_access_role_error_mapper,
            request_options=request_options,
        )

    async def describe_exclusions(
        self,
        x_amz_target: XAmzTargetDescribeExclusionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeExclusionsErrorBody]:
        """Describes the exclusions that are specified by the exclusions' ARNs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#DescribeExclusions"),
            headers=[
                param[XAmzTargetDescribeExclusionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_exclusions_error_mapper,
            request_options=request_options,
        )

    async def describe_resource_groups(
        self,
        x_amz_target: XAmzTargetDescribeResourceGroupsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeResourceGroupsErrorBody]:
        """Describes the resource groups that are specified by the ARNs of the resource groups.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#DescribeResourceGroups"),
            headers=[
                param[XAmzTargetDescribeResourceGroupsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_resource_groups_error_mapper,
            request_options=request_options,
        )

    async def describe_rules_packages(
        self,
        x_amz_target: XAmzTargetDescribeRulesPackagesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeRulesPackagesErrorBody]:
        """Describes the rules packages that are specified by the ARNs of the rules packages.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#DescribeRulesPackages"),
            headers=[
                param[XAmzTargetDescribeRulesPackagesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_rules_packages_error_mapper,
            request_options=request_options,
        )

    async def get_assessment_report(
        self,
        x_amz_target: XAmzTargetGetAssessmentReportOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetAssessmentReportErrorBody]:
        """Produces an assessment report that includes detailed and comprehensive results of a specified assessment run.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#GetAssessmentReport"),
            headers=[
                param[XAmzTargetGetAssessmentReportOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_assessment_report_error_mapper,
            request_options=request_options,
        )

    async def get_clusters_for_image(
        self,
        *,
        body: ClusterGetRequest | ClusterGetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetClustersForImageResponse, GetClustersForImageErrorBody]:
        """Returns a list of clusters and metadata associated with an image.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/cluster/get"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ClusterGetRequest | ClusterGetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetClustersForImageResponse],
            error_mapper=get_clusters_for_image_error_mapper,
            request_options=request_options,
        )

    async def get_exclusions_preview(
        self,
        x_amz_target: XAmzTargetGetExclusionsPreviewOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetExclusionsPreviewErrorBody]:
        """Retrieves the exclusions preview (a list of ExclusionPreview objects) specified by the preview token. You can
        obtain the preview token by running the CreateExclusionsPreview API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#GetExclusionsPreview"),
            headers=[
                param[XAmzTargetGetExclusionsPreviewOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_exclusions_preview_error_mapper,
            request_options=request_options,
        )

    async def get_telemetry_metadata(
        self,
        x_amz_target: XAmzTargetGetTelemetryMetadataOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetTelemetryMetadataErrorBody]:
        """Information about the data that is collected for the specified assessment run.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#GetTelemetryMetadata"),
            headers=[
                param[XAmzTargetGetTelemetryMetadataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_telemetry_metadata_error_mapper,
            request_options=request_options,
        )

    async def list_assessment_run_agents(
        self,
        x_amz_target: XAmzTargetListAssessmentRunAgentsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAssessmentRunAgentsErrorBody]:
        """Lists the agents of the assessment runs that are specified by the ARNs of the assessment runs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#ListAssessmentRunAgents"),
            headers=[
                param[XAmzTargetListAssessmentRunAgentsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_assessment_run_agents_error_mapper,
            request_options=request_options,
        )

    async def list_connector_scan_configurations(
        self,
        *,
        body: ConnectorscanconfigurationsListRequest | ConnectorscanconfigurationsListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListConnectorScanConfigurationsResponse, ListConnectorScanConfigurationsErrorBody]:
        """Lists scan configurations for Amazon Web Services Config connectors. Results are paginated. Use the nextToken
        parameter to retrieve the next page of results.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/connectorscanconfigurations/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ConnectorscanconfigurationsListRequest | ConnectorscanconfigurationsListRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListConnectorScanConfigurationsResponse],
            error_mapper=list_connector_scan_configurations_error_mapper,
            request_options=request_options,
        )

    async def list_event_subscriptions(
        self,
        x_amz_target: XAmzTargetListEventSubscriptionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListEventSubscriptionsErrorBody]:
        """Lists all the event subscriptions for the assessment template that is specified by the ARN of the assessment
        template. For more information, see SubscribeToEvent and UnsubscribeFromEvent.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#ListEventSubscriptions"),
            headers=[
                param[XAmzTargetListEventSubscriptionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_event_subscriptions_error_mapper,
            request_options=request_options,
        )

    async def list_exclusions(
        self, x_amz_target: XAmzTargetListExclusionsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListExclusionsErrorBody]:
        """List exclusions that are generated by the assessment run.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#ListExclusions"),
            headers=[
                param[XAmzTargetListExclusionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_exclusions_error_mapper,
            request_options=request_options,
        )

    async def list_rules_packages(
        self,
        x_amz_target: XAmzTargetListRulesPackagesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListRulesPackagesErrorBody]:
        """Lists all available Amazon Inspector rules packages.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#ListRulesPackages"),
            headers=[
                param[XAmzTargetListRulesPackagesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_rules_packages_error_mapper,
            request_options=request_options,
        )

    async def preview_agents(
        self,
        x_amz_target: XAmzTargetInspector2OperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PreviewAgentsErrorBody]:
        """Previews the agents installed on the EC2 instances that are part of the specified assessment target.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#PreviewAgents"),
            headers=[
                param[XAmzTargetInspector2OperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=preview_agents_error_mapper,
            request_options=request_options,
        )

    async def register_cross_account_access_role(
        self,
        x_amz_target: XAmzTargetRegisterCrossAccountAccessRoleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RegisterCrossAccountAccessRoleErrorBody]:
        """Registers the IAM role that grants Amazon Inspector access to AWS Services needed to perform security
        assessments.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#RegisterCrossAccountAccessRole"),
            headers=[
                param[XAmzTargetRegisterCrossAccountAccessRoleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=register_cross_account_access_role_error_mapper,
            request_options=request_options,
        )

    async def remove_attributes_from_findings(
        self,
        x_amz_target: XAmzTargetRemoveAttributesFromFindingsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RemoveAttributesFromFindingsErrorBody]:
        """Removes entire attributes (key and value pairs) from the findings that are specified by the ARNs of the
        findings where an attribute with the specified key exists.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#RemoveAttributesFromFindings"),
            headers=[
                param[XAmzTargetRemoveAttributesFromFindingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=remove_attributes_from_findings_error_mapper,
            request_options=request_options,
        )

    async def scan_sbom(
        self,
        *,
        body: ScanSbomRequest | ScanSbomRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ScanSbomResponse, ScanSbomErrorBody]:
        """Scans a provided CycloneDX 1.5 SBOM and reports on any vulnerabilities discovered in that SBOM. You can
        generate compatible SBOMs for your resources using the Amazon Inspector SBOM generator. The output of this
        action reports NVD and CVSS scores when NVD and CVSS scores are available. Because the output reports both
        scores, you might notice a discrepency between them. However, you can triage the severity of either score
        depending on the vendor of your choosing.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/scan/sbom"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ScanSbomRequest | ScanSbomRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ScanSbomResponse],
            error_mapper=scan_sbom_error_mapper,
            request_options=request_options,
        )

    async def subscribe_to_event(
        self, x_amz_target: XAmzTargetSubscribeToEventOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, SubscribeToEventErrorBody]:
        """Enables the process of sending Amazon Simple Notification Service (SNS) notifications about a specified event
        to a specified SNS topic.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#SubscribeToEvent"),
            headers=[
                param[XAmzTargetSubscribeToEventOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=subscribe_to_event_error_mapper,
            request_options=request_options,
        )

    async def unsubscribe_from_event(
        self,
        x_amz_target: XAmzTargetUnsubscribeFromEventOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UnsubscribeFromEventErrorBody]:
        """Disables the process of sending Amazon Simple Notification Service (SNS) notifications about a specified
        event to a specified SNS topic.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#UnsubscribeFromEvent"),
            headers=[
                param[XAmzTargetUnsubscribeFromEventOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=unsubscribe_from_event_error_mapper,
            request_options=request_options,
        )

    async def update_connector_scan_configuration(
        self,
        *,
        body: ConnectorscanconfigurationUpdateRequest | ConnectorscanconfigurationUpdateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateConnectorScanConfigurationErrorBody]:
        """Updates scan configuration settings for resources associated with an Amazon Web Services Config connector.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/connectorscanconfiguration/update"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                ConnectorscanconfigurationUpdateRequest | ConnectorscanconfigurationUpdateRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_connector_scan_configuration_error_mapper,
            request_options=request_options,
        )
