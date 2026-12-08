<!-- Generated file — do not edit; regenerated with the SDK. -->

# Codesecurity — operations

Accessor: `client.codesecurity` · Source: `amazon_inspector/apis/codesecurity.py` · 15 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.codesecurity.batch_associate_code_security_scan_configuration

- **Route**: `POST /codesecurity/scan-configuration/batch/associate`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_associate_code_security_scan_configuration(*, body: CodesecurityScanConfigurationBatchAssociateRequest | CodesecurityScanConfigurationBatchAssociateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `BatchAssociateCodeSecurityScanConfigurationResponse`
- **Returns (raw)**: `ApiResult[BatchAssociateCodeSecurityScanConfigurationResponse, BatchAssociateCodeSecurityScanConfigurationErrorBody]`
- **Error**: `BatchAssociateCodeSecurityScanConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CodesecurityScanConfigurationBatchAssociateRequest` | `amazon_inspector/models/codesecurity_scan_configuration_batch_associate_request.py` |
| `CodesecurityScanConfigurationBatchAssociateRequestDict` | `amazon_inspector/models/codesecurity_scan_configuration_batch_associate_request.py` |
| `BatchAssociateCodeSecurityScanConfigurationResponse` | `amazon_inspector/models/batch_associate_code_security_scan_configuration_response.py` |
| `BatchAssociateCodeSecurityScanConfigurationErrorBody` | `amazon_inspector/errors/batch_associate_code_security_scan_configuration_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_inspector/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_inspector/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.codesecurity.batch_disassociate_code_security_scan_configuration

- **Route**: `POST /codesecurity/scan-configuration/batch/disassociate`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_disassociate_code_security_scan_configuration(*, body: CodesecurityScanConfigurationBatchDisassociateRequest | CodesecurityScanConfigurationBatchDisassociateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `BatchDisassociateCodeSecurityScanConfigurationResponse`
- **Returns (raw)**: `ApiResult[BatchDisassociateCodeSecurityScanConfigurationResponse, BatchDisassociateCodeSecurityScanConfigurationErrorBody]`
- **Error**: `BatchDisassociateCodeSecurityScanConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CodesecurityScanConfigurationBatchDisassociateRequest` | `amazon_inspector/models/codesecurity_scan_configuration_batch_disassociate_request.py` |
| `CodesecurityScanConfigurationBatchDisassociateRequestDict` | `amazon_inspector/models/codesecurity_scan_configuration_batch_disassociate_request.py` |
| `BatchDisassociateCodeSecurityScanConfigurationResponse` | `amazon_inspector/models/batch_disassociate_code_security_scan_configuration_response.py` |
| `BatchDisassociateCodeSecurityScanConfigurationErrorBody` | `amazon_inspector/errors/batch_disassociate_code_security_scan_configuration_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_inspector/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_inspector/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.codesecurity.create_code_security_integration

- **Route**: `POST /codesecurity/integration/create`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_code_security_integration(*, body: CodesecurityIntegrationCreateRequest | CodesecurityIntegrationCreateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateCodeSecurityIntegrationResponse`
- **Returns (raw)**: `ApiResult[CreateCodeSecurityIntegrationResponse, CreateCodeSecurityIntegrationErrorBody]`
- **Error**: `CreateCodeSecurityIntegrationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CodesecurityIntegrationCreateRequest` | `amazon_inspector/models/codesecurity_integration_create_request.py` |
| `CodesecurityIntegrationCreateRequestDict` | `amazon_inspector/models/codesecurity_integration_create_request.py` |
| `CreateCodeSecurityIntegrationResponse` | `amazon_inspector/models/create_code_security_integration_response.py` |
| `CreateCodeSecurityIntegrationErrorBody` | `amazon_inspector/errors/create_code_security_integration_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_inspector/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ConflictException` | `amazon_inspector/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.codesecurity.create_code_security_scan_configuration

- **Route**: `POST /codesecurity/scan-configuration/create`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_code_security_scan_configuration(*, body: CodesecurityScanConfigurationCreateRequest | CodesecurityScanConfigurationCreateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateCodeSecurityScanConfigurationResponse`
- **Returns (raw)**: `ApiResult[CreateCodeSecurityScanConfigurationResponse, CreateCodeSecurityScanConfigurationErrorBody]`
- **Error**: `CreateCodeSecurityScanConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CodesecurityScanConfigurationCreateRequest` | `amazon_inspector/models/codesecurity_scan_configuration_create_request.py` |
| `CodesecurityScanConfigurationCreateRequestDict` | `amazon_inspector/models/codesecurity_scan_configuration_create_request.py` |
| `CreateCodeSecurityScanConfigurationResponse` | `amazon_inspector/models/create_code_security_scan_configuration_response.py` |
| `CreateCodeSecurityScanConfigurationErrorBody` | `amazon_inspector/errors/create_code_security_scan_configuration_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_inspector/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ConflictException` | `amazon_inspector/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.codesecurity.delete_code_security_integration

- **Route**: `POST /codesecurity/integration/delete`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_code_security_integration(*, body: CodesecurityIntegrationDeleteRequest | CodesecurityIntegrationDeleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DeleteCodeSecurityIntegrationResponse`
- **Returns (raw)**: `ApiResult[DeleteCodeSecurityIntegrationResponse, DeleteCodeSecurityIntegrationErrorBody]`
- **Error**: `DeleteCodeSecurityIntegrationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CodesecurityIntegrationDeleteRequest` | `amazon_inspector/models/codesecurity_integration_delete_request.py` |
| `CodesecurityIntegrationDeleteRequestDict` | `amazon_inspector/models/codesecurity_integration_delete_request.py` |
| `DeleteCodeSecurityIntegrationResponse` | `amazon_inspector/models/delete_code_security_integration_response.py` |
| `DeleteCodeSecurityIntegrationErrorBody` | `amazon_inspector/errors/delete_code_security_integration_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_inspector/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.codesecurity.delete_code_security_scan_configuration

- **Route**: `POST /codesecurity/scan-configuration/delete`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_code_security_scan_configuration(*, body: CodesecurityScanConfigurationDeleteRequest | CodesecurityScanConfigurationDeleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DeleteCodeSecurityScanConfigurationResponse`
- **Returns (raw)**: `ApiResult[DeleteCodeSecurityScanConfigurationResponse, DeleteCodeSecurityScanConfigurationErrorBody]`
- **Error**: `DeleteCodeSecurityScanConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CodesecurityScanConfigurationDeleteRequest` | `amazon_inspector/models/codesecurity_scan_configuration_delete_request.py` |
| `CodesecurityScanConfigurationDeleteRequestDict` | `amazon_inspector/models/codesecurity_scan_configuration_delete_request.py` |
| `DeleteCodeSecurityScanConfigurationResponse` | `amazon_inspector/models/delete_code_security_scan_configuration_response.py` |
| `DeleteCodeSecurityScanConfigurationErrorBody` | `amazon_inspector/errors/delete_code_security_scan_configuration_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_inspector/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.codesecurity.get_code_security_integration

- **Route**: `POST /codesecurity/integration/get`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_code_security_integration(*, body: CodesecurityIntegrationGetRequest | CodesecurityIntegrationGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetCodeSecurityIntegrationResponse`
- **Returns (raw)**: `ApiResult[GetCodeSecurityIntegrationResponse, GetCodeSecurityIntegrationErrorBody]`
- **Error**: `GetCodeSecurityIntegrationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CodesecurityIntegrationGetRequest` | `amazon_inspector/models/codesecurity_integration_get_request.py` |
| `CodesecurityIntegrationGetRequestDict` | `amazon_inspector/models/codesecurity_integration_get_request.py` |
| `GetCodeSecurityIntegrationResponse` | `amazon_inspector/models/get_code_security_integration_response.py` |
| `GetCodeSecurityIntegrationErrorBody` | `amazon_inspector/errors/get_code_security_integration_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_inspector/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.codesecurity.get_code_security_scan

- **Route**: `POST /codesecurity/scan/get`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_code_security_scan(*, body: CodesecurityScanGetRequest | CodesecurityScanGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetCodeSecurityScanResponse`
- **Returns (raw)**: `ApiResult[GetCodeSecurityScanResponse, GetCodeSecurityScanErrorBody]`
- **Error**: `GetCodeSecurityScanErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CodesecurityScanGetRequest` | `amazon_inspector/models/codesecurity_scan_get_request.py` |
| `CodesecurityScanGetRequestDict` | `amazon_inspector/models/codesecurity_scan_get_request.py` |
| `GetCodeSecurityScanResponse` | `amazon_inspector/models/get_code_security_scan_response.py` |
| `GetCodeSecurityScanErrorBody` | `amazon_inspector/errors/get_code_security_scan_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_inspector/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_inspector/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.codesecurity.get_code_security_scan_configuration

- **Route**: `POST /codesecurity/scan-configuration/get`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_code_security_scan_configuration(*, body: CodesecurityScanConfigurationGetRequest | CodesecurityScanConfigurationGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetCodeSecurityScanConfigurationResponse`
- **Returns (raw)**: `ApiResult[GetCodeSecurityScanConfigurationResponse, GetCodeSecurityScanConfigurationErrorBody]`
- **Error**: `GetCodeSecurityScanConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CodesecurityScanConfigurationGetRequest` | `amazon_inspector/models/codesecurity_scan_configuration_get_request.py` |
| `CodesecurityScanConfigurationGetRequestDict` | `amazon_inspector/models/codesecurity_scan_configuration_get_request.py` |
| `GetCodeSecurityScanConfigurationResponse` | `amazon_inspector/models/get_code_security_scan_configuration_response.py` |
| `GetCodeSecurityScanConfigurationErrorBody` | `amazon_inspector/errors/get_code_security_scan_configuration_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_inspector/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.codesecurity.list_code_security_integrations

- **Route**: `POST /codesecurity/integration/list`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_code_security_integrations(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListCodeSecurityIntegrationsResponse`
- **Returns (raw)**: `ApiResult[ListCodeSecurityIntegrationsResponse, ListCodeSecurityIntegrationsErrorBody]`
- **Error**: `ListCodeSecurityIntegrationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListCodeSecurityIntegrationsResponse` | `amazon_inspector/models/list_code_security_integrations_response.py` |
| `ListCodeSecurityIntegrationsErrorBody` | `amazon_inspector/errors/list_code_security_integrations_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.codesecurity.list_code_security_scan_configuration_associations

- **Route**: `POST /codesecurity/scan-configuration/associations/list`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_code_security_scan_configuration_associations(*, next_token: str | None = None, max_results: int | None = None, body: CodesecurityScanConfigurationAssociationsListRequest | CodesecurityScanConfigurationAssociationsListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults` · `body` — JSON body
- **Returns (parsed)**: `ListCodeSecurityScanConfigurationAssociationsResponse`
- **Returns (raw)**: `ApiResult[ListCodeSecurityScanConfigurationAssociationsResponse, ListCodeSecurityScanConfigurationAssociationsErrorBody]`
- **Error**: `ListCodeSecurityScanConfigurationAssociationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CodesecurityScanConfigurationAssociationsListRequest` | `amazon_inspector/models/codesecurity_scan_configuration_associations_list_request.py` |
| `CodesecurityScanConfigurationAssociationsListRequestDict` | `amazon_inspector/models/codesecurity_scan_configuration_associations_list_request.py` |
| `ListCodeSecurityScanConfigurationAssociationsResponse` | `amazon_inspector/models/list_code_security_scan_configuration_associations_response.py` |
| `ListCodeSecurityScanConfigurationAssociationsErrorBody` | `amazon_inspector/errors/list_code_security_scan_configuration_associations_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_inspector/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.codesecurity.list_code_security_scan_configurations

- **Route**: `POST /codesecurity/scan-configuration/list`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_code_security_scan_configurations(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListCodeSecurityScanConfigurationsResponse`
- **Returns (raw)**: `ApiResult[ListCodeSecurityScanConfigurationsResponse, ListCodeSecurityScanConfigurationsErrorBody]`
- **Error**: `ListCodeSecurityScanConfigurationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListCodeSecurityScanConfigurationsResponse` | `amazon_inspector/models/list_code_security_scan_configurations_response.py` |
| `ListCodeSecurityScanConfigurationsErrorBody` | `amazon_inspector/errors/list_code_security_scan_configurations_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_inspector/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.codesecurity.start_code_security_scan

- **Route**: `POST /codesecurity/scan/start`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_code_security_scan(*, body: CodesecurityScanStartRequest | CodesecurityScanStartRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartCodeSecurityScanResponse`
- **Returns (raw)**: `ApiResult[StartCodeSecurityScanResponse, StartCodeSecurityScanErrorBody]`
- **Error**: `StartCodeSecurityScanErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CodesecurityScanStartRequest` | `amazon_inspector/models/codesecurity_scan_start_request.py` |
| `CodesecurityScanStartRequestDict` | `amazon_inspector/models/codesecurity_scan_start_request.py` |
| `StartCodeSecurityScanResponse` | `amazon_inspector/models/start_code_security_scan_response.py` |
| `StartCodeSecurityScanErrorBody` | `amazon_inspector/errors/start_code_security_scan_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_inspector/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_inspector/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.codesecurity.update_code_security_integration

- **Route**: `POST /codesecurity/integration/update`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_code_security_integration(*, body: CodesecurityIntegrationUpdateRequest | CodesecurityIntegrationUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `UpdateCodeSecurityIntegrationResponse`
- **Returns (raw)**: `ApiResult[UpdateCodeSecurityIntegrationResponse, UpdateCodeSecurityIntegrationErrorBody]`
- **Error**: `UpdateCodeSecurityIntegrationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CodesecurityIntegrationUpdateRequest` | `amazon_inspector/models/codesecurity_integration_update_request.py` |
| `CodesecurityIntegrationUpdateRequestDict` | `amazon_inspector/models/codesecurity_integration_update_request.py` |
| `UpdateCodeSecurityIntegrationResponse` | `amazon_inspector/models/update_code_security_integration_response.py` |
| `UpdateCodeSecurityIntegrationErrorBody` | `amazon_inspector/errors/update_code_security_integration_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_inspector/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_inspector/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.codesecurity.update_code_security_scan_configuration

- **Route**: `POST /codesecurity/scan-configuration/update`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_code_security_scan_configuration(*, body: CodesecurityScanConfigurationUpdateRequest | CodesecurityScanConfigurationUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `UpdateCodeSecurityScanConfigurationResponse`
- **Returns (raw)**: `ApiResult[UpdateCodeSecurityScanConfigurationResponse, UpdateCodeSecurityScanConfigurationErrorBody]`
- **Error**: `UpdateCodeSecurityScanConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CodesecurityScanConfigurationUpdateRequest` | `amazon_inspector/models/codesecurity_scan_configuration_update_request.py` |
| `CodesecurityScanConfigurationUpdateRequestDict` | `amazon_inspector/models/codesecurity_scan_configuration_update_request.py` |
| `UpdateCodeSecurityScanConfigurationResponse` | `amazon_inspector/models/update_code_security_scan_configuration_response.py` |
| `UpdateCodeSecurityScanConfigurationErrorBody` | `amazon_inspector/errors/update_code_security_scan_configuration_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_inspector/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_inspector/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

