<!-- Generated file — do not edit; regenerated with the SDK. -->

# Ec2Deepinspectionstatus — operations

Accessor: `client.ec2_deepinspectionstatus` · Source: `amazon_inspector/apis/ec2_deepinspectionstatus.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.ec2_deepinspectionstatus.batch_get_member_ec2_deep_inspection_status

- **Route**: `POST /ec2deepinspectionstatus/member/batch/get`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_get_member_ec2_deep_inspection_status(*, body: Ec2DeepinspectionstatusMemberBatchGetRequest | Ec2DeepinspectionstatusMemberBatchGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `BatchGetMemberEc2DeepInspectionStatusResponse`
- **Returns (raw)**: `ApiResult[BatchGetMemberEc2DeepInspectionStatusResponse, BatchGetMemberEc2DeepInspectionStatusErrorBody]`
- **Error**: `BatchGetMemberEc2DeepInspectionStatusErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Ec2DeepinspectionstatusMemberBatchGetRequest` | `amazon_inspector/models/ec2_deepinspectionstatus_member_batch_get_request.py` |
| `Ec2DeepinspectionstatusMemberBatchGetRequestDict` | `amazon_inspector/models/ec2_deepinspectionstatus_member_batch_get_request.py` |
| `BatchGetMemberEc2DeepInspectionStatusResponse` | `amazon_inspector/models/batch_get_member_ec2_deep_inspection_status_response.py` |
| `BatchGetMemberEc2DeepInspectionStatusErrorBody` | `amazon_inspector/errors/batch_get_member_ec2_deep_inspection_status_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.ec2_deepinspectionstatus.batch_update_member_ec2_deep_inspection_status

- **Route**: `POST /ec2deepinspectionstatus/member/batch/update`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_update_member_ec2_deep_inspection_status(*, body: Ec2DeepinspectionstatusMemberBatchUpdateRequest | Ec2DeepinspectionstatusMemberBatchUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `BatchUpdateMemberEc2DeepInspectionStatusResponse`
- **Returns (raw)**: `ApiResult[BatchUpdateMemberEc2DeepInspectionStatusResponse, BatchUpdateMemberEc2DeepInspectionStatusErrorBody]`
- **Error**: `BatchUpdateMemberEc2DeepInspectionStatusErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Ec2DeepinspectionstatusMemberBatchUpdateRequest` | `amazon_inspector/models/ec2_deepinspectionstatus_member_batch_update_request.py` |
| `Ec2DeepinspectionstatusMemberBatchUpdateRequestDict` | `amazon_inspector/models/ec2_deepinspectionstatus_member_batch_update_request.py` |
| `BatchUpdateMemberEc2DeepInspectionStatusResponse` | `amazon_inspector/models/batch_update_member_ec2_deep_inspection_status_response.py` |
| `BatchUpdateMemberEc2DeepInspectionStatusErrorBody` | `amazon_inspector/errors/batch_update_member_ec2_deep_inspection_status_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

