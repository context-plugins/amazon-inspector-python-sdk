<!-- Generated file — do not edit; regenerated with the SDK. -->

# ConnectorApi — operations

Accessor: `client.connector_api` · Source: `amazon_inspector/apis/connector_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.connector_api.create_connector

- **Route**: `POST /connector/create`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_connector(*, body: ConnectorCreateRequest | ConnectorCreateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateConnectorResponse`
- **Returns (raw)**: `ApiResult[CreateConnectorResponse, CreateConnectorErrorBody]`
- **Error**: `CreateConnectorErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ConnectorCreateRequest` | `amazon_inspector/models/connector_create_request.py` |
| `ConnectorCreateRequestDict` | `amazon_inspector/models/connector_create_request.py` |
| `CreateConnectorResponse` | `amazon_inspector/models/create_connector_response.py` |
| `CreateConnectorErrorBody` | `amazon_inspector/errors/create_connector_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_inspector/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ConflictException` | `amazon_inspector/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.connector_api.delete_connector

- **Route**: `POST /connector/delete`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_connector(*, body: ConnectorDeleteRequest | ConnectorDeleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteConnectorErrorBody]`
- **Error**: `DeleteConnectorErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ConnectorDeleteRequest` | `amazon_inspector/models/connector_delete_request.py` |
| `ConnectorDeleteRequestDict` | `amazon_inspector/models/connector_delete_request.py` |
| `DeleteConnectorErrorBody` | `amazon_inspector/errors/delete_connector_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_inspector/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_inspector/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.connector_api.list_connectors

- **Route**: `POST /connector/list`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_connectors(*, body: ConnectorListRequest | ConnectorListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListConnectorsResponse`
- **Returns (raw)**: `ApiResult[ListConnectorsResponse, ListConnectorsErrorBody]`
- **Error**: `ListConnectorsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ConnectorListRequest` | `amazon_inspector/models/connector_list_request.py` |
| `ConnectorListRequestDict` | `amazon_inspector/models/connector_list_request.py` |
| `ListConnectorsResponse` | `amazon_inspector/models/list_connectors_response.py` |
| `ListConnectorsErrorBody` | `amazon_inspector/errors/list_connectors_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.connector_api.update_connector

- **Route**: `POST /connector/update`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_connector(*, body: ConnectorUpdateRequest | ConnectorUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `UpdateConnectorResponse`
- **Returns (raw)**: `ApiResult[UpdateConnectorResponse, UpdateConnectorErrorBody]`
- **Error**: `UpdateConnectorErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ConnectorUpdateRequest` | `amazon_inspector/models/connector_update_request.py` |
| `ConnectorUpdateRequestDict` | `amazon_inspector/models/connector_update_request.py` |
| `UpdateConnectorResponse` | `amazon_inspector/models/update_connector_response.py` |
| `UpdateConnectorErrorBody` | `amazon_inspector/errors/update_connector_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_inspector/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_inspector/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

