<!-- Generated file — do not edit; regenerated with the SDK. -->

# Ondemand — operations

Accessor: `client.ondemand` · Source: `amazon_inspector/apis/ondemand.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.ondemand.get_on_demand_scan_status

- **Route**: `POST /ondemand/scan/status`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_on_demand_scan_status(*, body: OndemandScanStatusRequest | OndemandScanStatusRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetOnDemandScanStatusResponse`
- **Returns (raw)**: `ApiResult[GetOnDemandScanStatusResponse, GetOnDemandScanStatusErrorBody]`
- **Error**: `GetOnDemandScanStatusErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OndemandScanStatusRequest` | `amazon_inspector/models/ondemand_scan_status_request.py` |
| `OndemandScanStatusRequestDict` | `amazon_inspector/models/ondemand_scan_status_request.py` |
| `GetOnDemandScanStatusResponse` | `amazon_inspector/models/get_on_demand_scan_status_response.py` |
| `GetOnDemandScanStatusErrorBody` | `amazon_inspector/errors/get_on_demand_scan_status_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_inspector/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.ondemand.list_on_demand_scans

- **Route**: `POST /ondemand/scans`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_on_demand_scans(*, body: OndemandScansRequest | OndemandScansRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListOnDemandScansResponse`
- **Returns (raw)**: `ApiResult[ListOnDemandScansResponse, ListOnDemandScansErrorBody]`
- **Error**: `ListOnDemandScansErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OndemandScansRequest` | `amazon_inspector/models/ondemand_scans_request.py` |
| `OndemandScansRequestDict` | `amazon_inspector/models/ondemand_scans_request.py` |
| `ListOnDemandScansResponse` | `amazon_inspector/models/list_on_demand_scans_response.py` |
| `ListOnDemandScansErrorBody` | `amazon_inspector/errors/list_on_demand_scans_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.ondemand.start_on_demand_scan

- **Route**: `POST /ondemand/scan`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_on_demand_scan(*, body: OndemandScanRequest | OndemandScanRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartOnDemandScanResponse`
- **Returns (raw)**: `ApiResult[StartOnDemandScanResponse, StartOnDemandScanErrorBody]`
- **Error**: `StartOnDemandScanErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OndemandScanRequest` | `amazon_inspector/models/ondemand_scan_request.py` |
| `OndemandScanRequestDict` | `amazon_inspector/models/ondemand_scan_request.py` |
| `StartOnDemandScanResponse` | `amazon_inspector/models/start_on_demand_scan_response.py` |
| `StartOnDemandScanErrorBody` | `amazon_inspector/errors/start_on_demand_scan_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ConflictException` | `amazon_inspector/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

