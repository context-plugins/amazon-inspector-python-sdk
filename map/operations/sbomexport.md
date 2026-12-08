<!-- Generated file — do not edit; regenerated with the SDK. -->

# Sbomexport — operations

Accessor: `client.sbomexport` · Source: `amazon_inspector/apis/sbomexport.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.sbomexport.cancel_sbom_export

- **Route**: `POST /sbomexport/cancel`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def cancel_sbom_export(*, body: SbomexportCancelRequest | SbomexportCancelRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CancelSbomExportResponse`
- **Returns (raw)**: `ApiResult[CancelSbomExportResponse, CancelSbomExportErrorBody]`
- **Error**: `CancelSbomExportErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SbomexportCancelRequest` | `amazon_inspector/models/sbomexport_cancel_request.py` |
| `SbomexportCancelRequestDict` | `amazon_inspector/models/sbomexport_cancel_request.py` |
| `CancelSbomExportResponse` | `amazon_inspector/models/cancel_sbom_export_response.py` |
| `CancelSbomExportErrorBody` | `amazon_inspector/errors/cancel_sbom_export_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_inspector/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.sbomexport.create_sbom_export

- **Route**: `POST /sbomexport/create`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_sbom_export(*, body: SbomexportCreateRequest | SbomexportCreateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateSbomExportResponse`
- **Returns (raw)**: `ApiResult[CreateSbomExportResponse, CreateSbomExportErrorBody]`
- **Error**: `CreateSbomExportErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SbomexportCreateRequest` | `amazon_inspector/models/sbomexport_create_request.py` |
| `SbomexportCreateRequestDict` | `amazon_inspector/models/sbomexport_create_request.py` |
| `CreateSbomExportResponse` | `amazon_inspector/models/create_sbom_export_response.py` |
| `CreateSbomExportErrorBody` | `amazon_inspector/errors/create_sbom_export_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_inspector/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.sbomexport.get_sbom_export

- **Route**: `POST /sbomexport/get`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_sbom_export(*, body: SbomexportGetRequest | SbomexportGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetSbomExportResponse`
- **Returns (raw)**: `ApiResult[GetSbomExportResponse, GetSbomExportErrorBody]`
- **Error**: `GetSbomExportErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SbomexportGetRequest` | `amazon_inspector/models/sbomexport_get_request.py` |
| `SbomexportGetRequestDict` | `amazon_inspector/models/sbomexport_get_request.py` |
| `GetSbomExportResponse` | `amazon_inspector/models/get_sbom_export_response.py` |
| `GetSbomExportErrorBody` | `amazon_inspector/errors/get_sbom_export_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_inspector/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

