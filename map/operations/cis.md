<!-- Generated file — do not edit; regenerated with the SDK. -->

# Cis — operations

Accessor: `client.cis` · Source: `amazon_inspector/apis/cis.py` · 9 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.cis.create_cis_scan_configuration

- **Route**: `POST /cis/scan-configuration/create`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_cis_scan_configuration(*, body: CisScanConfigurationCreateRequest | CisScanConfigurationCreateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateCisScanConfigurationResponse`
- **Returns (raw)**: `ApiResult[CreateCisScanConfigurationResponse, CreateCisScanConfigurationErrorBody]`
- **Error**: `CreateCisScanConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CisScanConfigurationCreateRequest` | `amazon_inspector/models/cis_scan_configuration_create_request.py` |
| `CisScanConfigurationCreateRequestDict` | `amazon_inspector/models/cis_scan_configuration_create_request.py` |
| `CreateCisScanConfigurationResponse` | `amazon_inspector/models/create_cis_scan_configuration_response.py` |
| `CreateCisScanConfigurationErrorBody` | `amazon_inspector/errors/create_cis_scan_configuration_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.cis.delete_cis_scan_configuration

- **Route**: `POST /cis/scan-configuration/delete`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_cis_scan_configuration(*, body: DeleteCisScanConfigurationResponse | DeleteCisScanConfigurationResponseDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DeleteCisScanConfigurationResponse`
- **Returns (raw)**: `ApiResult[DeleteCisScanConfigurationResponse, DeleteCisScanConfigurationErrorBody]`
- **Error**: `DeleteCisScanConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteCisScanConfigurationResponse` | `amazon_inspector/models/delete_cis_scan_configuration_response.py` |
| `DeleteCisScanConfigurationResponseDict` | `amazon_inspector/models/delete_cis_scan_configuration_response.py` |
| `DeleteCisScanConfigurationErrorBody` | `amazon_inspector/errors/delete_cis_scan_configuration_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_inspector/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.cis.get_cis_scan_report

- **Route**: `POST /cis/scan/report/get`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_cis_scan_report(*, body: CisScanReportGetRequest | CisScanReportGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetCisScanReportResponse`
- **Returns (raw)**: `ApiResult[GetCisScanReportResponse, GetCisScanReportErrorBody]`
- **Error**: `GetCisScanReportErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CisScanReportGetRequest` | `amazon_inspector/models/cis_scan_report_get_request.py` |
| `CisScanReportGetRequestDict` | `amazon_inspector/models/cis_scan_report_get_request.py` |
| `GetCisScanReportResponse` | `amazon_inspector/models/get_cis_scan_report_response.py` |
| `GetCisScanReportErrorBody` | `amazon_inspector/errors/get_cis_scan_report_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_inspector/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.cis.get_cis_scan_result_details

- **Route**: `POST /cis/scan-result/details/get`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_cis_scan_result_details(*, body: CisScanResultDetailsGetRequest | CisScanResultDetailsGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetCisScanResultDetailsResponse`
- **Returns (raw)**: `ApiResult[GetCisScanResultDetailsResponse, GetCisScanResultDetailsErrorBody]`
- **Error**: `GetCisScanResultDetailsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CisScanResultDetailsGetRequest` | `amazon_inspector/models/cis_scan_result_details_get_request.py` |
| `CisScanResultDetailsGetRequestDict` | `amazon_inspector/models/cis_scan_result_details_get_request.py` |
| `GetCisScanResultDetailsResponse` | `amazon_inspector/models/get_cis_scan_result_details_response.py` |
| `GetCisScanResultDetailsErrorBody` | `amazon_inspector/errors/get_cis_scan_result_details_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.cis.list_cis_scan_configurations

- **Route**: `POST /cis/scan-configuration/list`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_cis_scan_configurations(*, body: CisScanConfigurationListRequest | CisScanConfigurationListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListCisScanConfigurationsResponse`
- **Returns (raw)**: `ApiResult[ListCisScanConfigurationsResponse, ListCisScanConfigurationsErrorBody]`
- **Error**: `ListCisScanConfigurationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CisScanConfigurationListRequest` | `amazon_inspector/models/cis_scan_configuration_list_request.py` |
| `CisScanConfigurationListRequestDict` | `amazon_inspector/models/cis_scan_configuration_list_request.py` |
| `ListCisScanConfigurationsResponse` | `amazon_inspector/models/list_cis_scan_configurations_response.py` |
| `ListCisScanConfigurationsErrorBody` | `amazon_inspector/errors/list_cis_scan_configurations_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.cis.list_cis_scan_results_aggregated_by_checks

- **Route**: `POST /cis/scan-result/check/list`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_cis_scan_results_aggregated_by_checks(*, body: CisScanResultCheckListRequest | CisScanResultCheckListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListCisScanResultsAggregatedByChecksResponse`
- **Returns (raw)**: `ApiResult[ListCisScanResultsAggregatedByChecksResponse, ListCisScanResultsAggregatedByChecksErrorBody]`
- **Error**: `ListCisScanResultsAggregatedByChecksErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CisScanResultCheckListRequest` | `amazon_inspector/models/cis_scan_result_check_list_request.py` |
| `CisScanResultCheckListRequestDict` | `amazon_inspector/models/cis_scan_result_check_list_request.py` |
| `ListCisScanResultsAggregatedByChecksResponse` | `amazon_inspector/models/list_cis_scan_results_aggregated_by_checks_response.py` |
| `ListCisScanResultsAggregatedByChecksErrorBody` | `amazon_inspector/errors/list_cis_scan_results_aggregated_by_checks_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.cis.list_cis_scan_results_aggregated_by_target_resource

- **Route**: `POST /cis/scan-result/resource/list`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_cis_scan_results_aggregated_by_target_resource(*, body: CisScanResultResourceListRequest | CisScanResultResourceListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListCisScanResultsAggregatedByTargetResourceResponse`
- **Returns (raw)**: `ApiResult[ListCisScanResultsAggregatedByTargetResourceResponse, ListCisScanResultsAggregatedByTargetResourceErrorBody]`
- **Error**: `ListCisScanResultsAggregatedByTargetResourceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CisScanResultResourceListRequest` | `amazon_inspector/models/cis_scan_result_resource_list_request.py` |
| `CisScanResultResourceListRequestDict` | `amazon_inspector/models/cis_scan_result_resource_list_request.py` |
| `ListCisScanResultsAggregatedByTargetResourceResponse` | `amazon_inspector/models/list_cis_scan_results_aggregated_by_target_resource_response.py` |
| `ListCisScanResultsAggregatedByTargetResourceErrorBody` | `amazon_inspector/errors/list_cis_scan_results_aggregated_by_target_resource_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.cis.list_cis_scans

- **Route**: `POST /cis/scan/list`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_cis_scans(*, body: CisScanListRequest | CisScanListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListCisScansResponse`
- **Returns (raw)**: `ApiResult[ListCisScansResponse, ListCisScansErrorBody]`
- **Error**: `ListCisScansErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CisScanListRequest` | `amazon_inspector/models/cis_scan_list_request.py` |
| `CisScanListRequestDict` | `amazon_inspector/models/cis_scan_list_request.py` |
| `ListCisScansResponse` | `amazon_inspector/models/list_cis_scans_response.py` |
| `ListCisScansErrorBody` | `amazon_inspector/errors/list_cis_scans_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.cis.update_cis_scan_configuration

- **Route**: `POST /cis/scan-configuration/update`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_cis_scan_configuration(*, body: CisScanConfigurationUpdateRequest | CisScanConfigurationUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `UpdateCisScanConfigurationResponse`
- **Returns (raw)**: `ApiResult[UpdateCisScanConfigurationResponse, UpdateCisScanConfigurationErrorBody]`
- **Error**: `UpdateCisScanConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CisScanConfigurationUpdateRequest` | `amazon_inspector/models/cis_scan_configuration_update_request.py` |
| `CisScanConfigurationUpdateRequestDict` | `amazon_inspector/models/cis_scan_configuration_update_request.py` |
| `UpdateCisScanConfigurationResponse` | `amazon_inspector/models/update_cis_scan_configuration_response.py` |
| `UpdateCisScanConfigurationErrorBody` | `amazon_inspector/errors/update_cis_scan_configuration_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_inspector/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

