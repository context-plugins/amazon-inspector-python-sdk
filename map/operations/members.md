<!-- Generated file — do not edit; regenerated with the SDK. -->

# Members — operations

Accessor: `client.members` · Source: `amazon_inspector/apis/members.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.members.associate_member

- **Route**: `POST /members/associate`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_member(*, body: MembersAssociateRequest | MembersAssociateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `AssociateMemberResponse`
- **Returns (raw)**: `ApiResult[AssociateMemberResponse, AssociateMemberErrorBody]`
- **Error**: `AssociateMemberErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MembersAssociateRequest` | `amazon_inspector/models/members_associate_request.py` |
| `MembersAssociateRequestDict` | `amazon_inspector/models/members_associate_request.py` |
| `AssociateMemberResponse` | `amazon_inspector/models/associate_member_response.py` |
| `AssociateMemberErrorBody` | `amazon_inspector/errors/associate_member_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_inspector/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.members.disassociate_member

- **Route**: `POST /members/disassociate`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disassociate_member(*, body: MembersDisassociateRequest | MembersDisassociateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DisassociateMemberResponse`
- **Returns (raw)**: `ApiResult[DisassociateMemberResponse, DisassociateMemberErrorBody]`
- **Error**: `DisassociateMemberErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MembersDisassociateRequest` | `amazon_inspector/models/members_disassociate_request.py` |
| `MembersDisassociateRequestDict` | `amazon_inspector/models/members_disassociate_request.py` |
| `DisassociateMemberResponse` | `amazon_inspector/models/disassociate_member_response.py` |
| `DisassociateMemberErrorBody` | `amazon_inspector/errors/disassociate_member_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.members.get_member

- **Route**: `POST /members/get`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_member(*, body: MembersGetRequest | MembersGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetMemberResponse`
- **Returns (raw)**: `ApiResult[GetMemberResponse, GetMemberErrorBody]`
- **Error**: `GetMemberErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MembersGetRequest` | `amazon_inspector/models/members_get_request.py` |
| `MembersGetRequestDict` | `amazon_inspector/models/members_get_request.py` |
| `GetMemberResponse` | `amazon_inspector/models/get_member_response.py` |
| `GetMemberErrorBody` | `amazon_inspector/errors/get_member_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_inspector/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.members.list_members

- **Route**: `POST /members/list`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_members(*, body: MembersListRequest | MembersListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListMembersResponse`
- **Returns (raw)**: `ApiResult[ListMembersResponse, ListMembersErrorBody]`
- **Error**: `ListMembersErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MembersListRequest` | `amazon_inspector/models/members_list_request.py` |
| `MembersListRequestDict` | `amazon_inspector/models/members_list_request.py` |
| `ListMembersResponse` | `amazon_inspector/models/list_members_response.py` |
| `ListMembersErrorBody` | `amazon_inspector/errors/list_members_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

