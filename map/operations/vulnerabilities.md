<!-- Generated file — do not edit; regenerated with the SDK. -->

# Vulnerabilities — operations

Accessor: `client.vulnerabilities` · Source: `amazon_inspector/apis/vulnerabilities.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.vulnerabilities.search_vulnerabilities

- **Route**: `POST /vulnerabilities/search`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def search_vulnerabilities(*, body: VulnerabilitiesSearchRequest | VulnerabilitiesSearchRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SearchVulnerabilitiesResponse`
- **Returns (raw)**: `ApiResult[SearchVulnerabilitiesResponse, SearchVulnerabilitiesErrorBody]`
- **Error**: `SearchVulnerabilitiesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `VulnerabilitiesSearchRequest` | `amazon_inspector/models/vulnerabilities_search_request.py` |
| `VulnerabilitiesSearchRequestDict` | `amazon_inspector/models/vulnerabilities_search_request.py` |
| `SearchVulnerabilitiesResponse` | `amazon_inspector/models/search_vulnerabilities_response.py` |
| `SearchVulnerabilitiesErrorBody` | `amazon_inspector/errors/search_vulnerabilities_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

