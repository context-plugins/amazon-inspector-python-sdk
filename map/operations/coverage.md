<!-- Generated file — do not edit; regenerated with the SDK. -->

# Coverage — operations

Accessor: `client.coverage` · Source: `amazon_inspector/apis/coverage.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.coverage.list_coverage

- **Route**: `POST /coverage/list`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_coverage(*, body: CoverageListRequest | CoverageListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListCoverageResponse`
- **Returns (raw)**: `ApiResult[ListCoverageResponse, ListCoverageErrorBody]`
- **Error**: `ListCoverageErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CoverageListRequest` | `amazon_inspector/models/coverage_list_request.py` |
| `CoverageListRequestDict` | `amazon_inspector/models/coverage_list_request.py` |
| `ListCoverageResponse` | `amazon_inspector/models/list_coverage_response.py` |
| `ListCoverageErrorBody` | `amazon_inspector/errors/list_coverage_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.coverage.list_coverage_statistics

- **Route**: `POST /coverage/statistics/list`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_coverage_statistics(*, body: CoverageStatisticsListRequest | CoverageStatisticsListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListCoverageStatisticsResponse`
- **Returns (raw)**: `ApiResult[ListCoverageStatisticsResponse, ListCoverageStatisticsErrorBody]`
- **Error**: `ListCoverageStatisticsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CoverageStatisticsListRequest` | `amazon_inspector/models/coverage_statistics_list_request.py` |
| `CoverageStatisticsListRequestDict` | `amazon_inspector/models/coverage_statistics_list_request.py` |
| `ListCoverageStatisticsResponse` | `amazon_inspector/models/list_coverage_statistics_response.py` |
| `ListCoverageStatisticsErrorBody` | `amazon_inspector/errors/list_coverage_statistics_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

