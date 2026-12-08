<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_inspector/apis/operations.py` · 23 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.add_attributes_to_findings

- **Route**: `POST /#AddAttributesToFindings`
- **Auth**: `sigv4`
- **Server**: `default_inspector2_assessment_run_api`
- **Signature**: `def add_attributes_to_findings(x_amz_target: XAmzTargetAddAttributesToFindingsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AddAttributesToFindingsErrorBody]`
- **Error**: `AddAttributesToFindingsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAddAttributesToFindingsOrStr` | `amazon_inspector/models/enums/x_amz_target_add_attributes_to_findings.py` |
| `AddAttributesToFindingsErrorBody` | `amazon_inspector/errors/add_attributes_to_findings_error.py` |

### client.operations.create_exclusions_preview

- **Route**: `POST /#CreateExclusionsPreview`
- **Auth**: `sigv4`
- **Server**: `default_inspector2_assessment_run_api`
- **Signature**: `def create_exclusions_preview(x_amz_target: XAmzTargetCreateExclusionsPreviewOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateExclusionsPreviewErrorBody]`
- **Error**: `CreateExclusionsPreviewErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateExclusionsPreviewOrStr` | `amazon_inspector/models/enums/x_amz_target_create_exclusions_preview.py` |
| `CreateExclusionsPreviewErrorBody` | `amazon_inspector/errors/create_exclusions_preview_error.py` |

### client.operations.create_resource_group

- **Route**: `POST /#CreateResourceGroup`
- **Auth**: `sigv4`
- **Server**: `default_inspector2_assessment_run_api`
- **Signature**: `def create_resource_group(x_amz_target: XAmzTargetCreateResourceGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateResourceGroupErrorBody]`
- **Error**: `CreateResourceGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateResourceGroupOrStr` | `amazon_inspector/models/enums/x_amz_target_create_resource_group.py` |
| `CreateResourceGroupErrorBody` | `amazon_inspector/errors/create_resource_group_error.py` |

### client.operations.describe_cross_account_access_role

- **Route**: `POST /#DescribeCrossAccountAccessRole`
- **Auth**: `sigv4`
- **Server**: `default_inspector2_assessment_run_api`
- **Signature**: `def describe_cross_account_access_role(x_amz_target: XAmzTargetDescribeCrossAccountAccessRoleOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeCrossAccountAccessRoleErrorBody]`
- **Error**: `DescribeCrossAccountAccessRoleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeCrossAccountAccessRoleOrStr` | `amazon_inspector/models/enums/x_amz_target_describe_cross_account_access_role.py` |
| `DescribeCrossAccountAccessRoleErrorBody` | `amazon_inspector/errors/describe_cross_account_access_role_error.py` |

### client.operations.describe_exclusions

- **Route**: `POST /#DescribeExclusions`
- **Auth**: `sigv4`
- **Server**: `default_inspector2_assessment_run_api`
- **Signature**: `def describe_exclusions(x_amz_target: XAmzTargetDescribeExclusionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeExclusionsErrorBody]`
- **Error**: `DescribeExclusionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeExclusionsOrStr` | `amazon_inspector/models/enums/x_amz_target_describe_exclusions.py` |
| `DescribeExclusionsErrorBody` | `amazon_inspector/errors/describe_exclusions_error.py` |

### client.operations.describe_resource_groups

- **Route**: `POST /#DescribeResourceGroups`
- **Auth**: `sigv4`
- **Server**: `default_inspector2_assessment_run_api`
- **Signature**: `def describe_resource_groups(x_amz_target: XAmzTargetDescribeResourceGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeResourceGroupsErrorBody]`
- **Error**: `DescribeResourceGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeResourceGroupsOrStr` | `amazon_inspector/models/enums/x_amz_target_describe_resource_groups.py` |
| `DescribeResourceGroupsErrorBody` | `amazon_inspector/errors/describe_resource_groups_error.py` |

### client.operations.describe_rules_packages

- **Route**: `POST /#DescribeRulesPackages`
- **Auth**: `sigv4`
- **Server**: `default_inspector2_assessment_run_api`
- **Signature**: `def describe_rules_packages(x_amz_target: XAmzTargetDescribeRulesPackagesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeRulesPackagesErrorBody]`
- **Error**: `DescribeRulesPackagesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeRulesPackagesOrStr` | `amazon_inspector/models/enums/x_amz_target_describe_rules_packages.py` |
| `DescribeRulesPackagesErrorBody` | `amazon_inspector/errors/describe_rules_packages_error.py` |

### client.operations.get_assessment_report

- **Route**: `POST /#GetAssessmentReport`
- **Auth**: `sigv4`
- **Server**: `default_inspector2_assessment_run_api`
- **Signature**: `def get_assessment_report(x_amz_target: XAmzTargetGetAssessmentReportOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetAssessmentReportErrorBody]`
- **Error**: `GetAssessmentReportErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetAssessmentReportOrStr` | `amazon_inspector/models/enums/x_amz_target_get_assessment_report.py` |
| `GetAssessmentReportErrorBody` | `amazon_inspector/errors/get_assessment_report_error.py` |

### client.operations.get_clusters_for_image

- **Route**: `POST /cluster/get`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_clusters_for_image(*, body: ClusterGetRequest | ClusterGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetClustersForImageResponse`
- **Returns (raw)**: `ApiResult[GetClustersForImageResponse, GetClustersForImageErrorBody]`
- **Error**: `GetClustersForImageErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ClusterGetRequest` | `amazon_inspector/models/cluster_get_request.py` |
| `ClusterGetRequestDict` | `amazon_inspector/models/cluster_get_request.py` |
| `GetClustersForImageResponse` | `amazon_inspector/models/get_clusters_for_image_response.py` |
| `GetClustersForImageErrorBody` | `amazon_inspector/errors/get_clusters_for_image_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.operations.get_exclusions_preview

- **Route**: `POST /#GetExclusionsPreview`
- **Auth**: `sigv4`
- **Server**: `default_inspector2_assessment_run_api`
- **Signature**: `def get_exclusions_preview(x_amz_target: XAmzTargetGetExclusionsPreviewOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetExclusionsPreviewErrorBody]`
- **Error**: `GetExclusionsPreviewErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetExclusionsPreviewOrStr` | `amazon_inspector/models/enums/x_amz_target_get_exclusions_preview.py` |
| `GetExclusionsPreviewErrorBody` | `amazon_inspector/errors/get_exclusions_preview_error.py` |

### client.operations.get_telemetry_metadata

- **Route**: `POST /#GetTelemetryMetadata`
- **Auth**: `sigv4`
- **Server**: `default_inspector2_assessment_run_api`
- **Signature**: `def get_telemetry_metadata(x_amz_target: XAmzTargetGetTelemetryMetadataOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetTelemetryMetadataErrorBody]`
- **Error**: `GetTelemetryMetadataErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetTelemetryMetadataOrStr` | `amazon_inspector/models/enums/x_amz_target_get_telemetry_metadata.py` |
| `GetTelemetryMetadataErrorBody` | `amazon_inspector/errors/get_telemetry_metadata_error.py` |

### client.operations.list_assessment_run_agents

- **Route**: `POST /#ListAssessmentRunAgents`
- **Auth**: `sigv4`
- **Server**: `default_inspector2_assessment_run_api`
- **Signature**: `def list_assessment_run_agents(x_amz_target: XAmzTargetListAssessmentRunAgentsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListAssessmentRunAgentsErrorBody]`
- **Error**: `ListAssessmentRunAgentsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListAssessmentRunAgentsOrStr` | `amazon_inspector/models/enums/x_amz_target_list_assessment_run_agents.py` |
| `ListAssessmentRunAgentsErrorBody` | `amazon_inspector/errors/list_assessment_run_agents_error.py` |

### client.operations.list_connector_scan_configurations

- **Route**: `POST /connectorscanconfigurations/list`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_connector_scan_configurations(*, body: ConnectorscanconfigurationsListRequest | ConnectorscanconfigurationsListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListConnectorScanConfigurationsResponse`
- **Returns (raw)**: `ApiResult[ListConnectorScanConfigurationsResponse, ListConnectorScanConfigurationsErrorBody]`
- **Error**: `ListConnectorScanConfigurationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ConnectorscanconfigurationsListRequest` | `amazon_inspector/models/connectorscanconfigurations_list_request.py` |
| `ConnectorscanconfigurationsListRequestDict` | `amazon_inspector/models/connectorscanconfigurations_list_request.py` |
| `ListConnectorScanConfigurationsResponse` | `amazon_inspector/models/list_connector_scan_configurations_response.py` |
| `ListConnectorScanConfigurationsErrorBody` | `amazon_inspector/errors/list_connector_scan_configurations_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.operations.list_event_subscriptions

- **Route**: `POST /#ListEventSubscriptions`
- **Auth**: `sigv4`
- **Server**: `default_inspector2_assessment_run_api`
- **Signature**: `def list_event_subscriptions(x_amz_target: XAmzTargetListEventSubscriptionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListEventSubscriptionsErrorBody]`
- **Error**: `ListEventSubscriptionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListEventSubscriptionsOrStr` | `amazon_inspector/models/enums/x_amz_target_list_event_subscriptions.py` |
| `ListEventSubscriptionsErrorBody` | `amazon_inspector/errors/list_event_subscriptions_error.py` |

### client.operations.list_exclusions

- **Route**: `POST /#ListExclusions`
- **Auth**: `sigv4`
- **Server**: `default_inspector2_assessment_run_api`
- **Signature**: `def list_exclusions(x_amz_target: XAmzTargetListExclusionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListExclusionsErrorBody]`
- **Error**: `ListExclusionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListExclusionsOrStr` | `amazon_inspector/models/enums/x_amz_target_list_exclusions.py` |
| `ListExclusionsErrorBody` | `amazon_inspector/errors/list_exclusions_error.py` |

### client.operations.list_rules_packages

- **Route**: `POST /#ListRulesPackages`
- **Auth**: `sigv4`
- **Server**: `default_inspector2_assessment_run_api`
- **Signature**: `def list_rules_packages(x_amz_target: XAmzTargetListRulesPackagesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListRulesPackagesErrorBody]`
- **Error**: `ListRulesPackagesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListRulesPackagesOrStr` | `amazon_inspector/models/enums/x_amz_target_list_rules_packages.py` |
| `ListRulesPackagesErrorBody` | `amazon_inspector/errors/list_rules_packages_error.py` |

### client.operations.preview_agents

- **Route**: `POST /#PreviewAgents`
- **Auth**: `sigv4`
- **Server**: `default_inspector2_assessment_run_api`
- **Signature**: `def preview_agents(x_amz_target: XAmzTargetInspector2OperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PreviewAgentsErrorBody]`
- **Error**: `PreviewAgentsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetInspector2OperationsApiOrStr` | `amazon_inspector/models/enums/x_amz_target_inspector2_operations_api.py` |
| `PreviewAgentsErrorBody` | `amazon_inspector/errors/preview_agents_error.py` |

### client.operations.register_cross_account_access_role

- **Route**: `POST /#RegisterCrossAccountAccessRole`
- **Auth**: `sigv4`
- **Server**: `default_inspector2_assessment_run_api`
- **Signature**: `def register_cross_account_access_role(x_amz_target: XAmzTargetRegisterCrossAccountAccessRoleOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RegisterCrossAccountAccessRoleErrorBody]`
- **Error**: `RegisterCrossAccountAccessRoleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRegisterCrossAccountAccessRoleOrStr` | `amazon_inspector/models/enums/x_amz_target_register_cross_account_access_role.py` |
| `RegisterCrossAccountAccessRoleErrorBody` | `amazon_inspector/errors/register_cross_account_access_role_error.py` |

### client.operations.remove_attributes_from_findings

- **Route**: `POST /#RemoveAttributesFromFindings`
- **Auth**: `sigv4`
- **Server**: `default_inspector2_assessment_run_api`
- **Signature**: `def remove_attributes_from_findings(x_amz_target: XAmzTargetRemoveAttributesFromFindingsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RemoveAttributesFromFindingsErrorBody]`
- **Error**: `RemoveAttributesFromFindingsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRemoveAttributesFromFindingsOrStr` | `amazon_inspector/models/enums/x_amz_target_remove_attributes_from_findings.py` |
| `RemoveAttributesFromFindingsErrorBody` | `amazon_inspector/errors/remove_attributes_from_findings_error.py` |

### client.operations.scan_sbom

- **Route**: `POST /scan/sbom`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def scan_sbom(*, body: ScanSbomRequest | ScanSbomRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ScanSbomResponse`
- **Returns (raw)**: `ApiResult[ScanSbomResponse, ScanSbomErrorBody]`
- **Error**: `ScanSbomErrorBody` — **Case A (typed)**
- **Error arms**: `InspectorScanValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InspectorScanInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ScanSbomRequest` | `amazon_inspector/models/scan_sbom_request.py` |
| `ScanSbomRequestDict` | `amazon_inspector/models/scan_sbom_request.py` |
| `ScanSbomResponse` | `amazon_inspector/models/scan_sbom_response.py` |
| `ScanSbomErrorBody` | `amazon_inspector/errors/scan_sbom_error.py` |
| `InspectorScanValidationException` | `amazon_inspector/models/inspector_scan_validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InspectorScanInternalServerException` | `amazon_inspector/models/inspector_scan_internal_server_exception.py` |

### client.operations.subscribe_to_event

- **Route**: `POST /#SubscribeToEvent`
- **Auth**: `sigv4`
- **Server**: `default_inspector2_assessment_run_api`
- **Signature**: `def subscribe_to_event(x_amz_target: XAmzTargetSubscribeToEventOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SubscribeToEventErrorBody]`
- **Error**: `SubscribeToEventErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetSubscribeToEventOrStr` | `amazon_inspector/models/enums/x_amz_target_subscribe_to_event.py` |
| `SubscribeToEventErrorBody` | `amazon_inspector/errors/subscribe_to_event_error.py` |

### client.operations.unsubscribe_from_event

- **Route**: `POST /#UnsubscribeFromEvent`
- **Auth**: `sigv4`
- **Server**: `default_inspector2_assessment_run_api`
- **Signature**: `def unsubscribe_from_event(x_amz_target: XAmzTargetUnsubscribeFromEventOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UnsubscribeFromEventErrorBody]`
- **Error**: `UnsubscribeFromEventErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUnsubscribeFromEventOrStr` | `amazon_inspector/models/enums/x_amz_target_unsubscribe_from_event.py` |
| `UnsubscribeFromEventErrorBody` | `amazon_inspector/errors/unsubscribe_from_event_error.py` |

### client.operations.update_connector_scan_configuration

- **Route**: `POST /connectorscanconfiguration/update`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_connector_scan_configuration(*, body: ConnectorscanconfigurationUpdateRequest | ConnectorscanconfigurationUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateConnectorScanConfigurationErrorBody]`
- **Error**: `UpdateConnectorScanConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ConnectorscanconfigurationUpdateRequest` | `amazon_inspector/models/connectorscanconfiguration_update_request.py` |
| `ConnectorscanconfigurationUpdateRequestDict` | `amazon_inspector/models/connectorscanconfiguration_update_request.py` |
| `UpdateConnectorScanConfigurationErrorBody` | `amazon_inspector/errors/update_connector_scan_configuration_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_inspector/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_inspector/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

