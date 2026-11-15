# Hermes Investigation / Điều tra Hermes

## 🇻🇳 Tiếng Việt

### Tóm tắt

Hermes Agent hiện exposes hai bề mặt liên quan cho browser sidecar:

1. một browser bridge trên localhost được thiết kế riêng cho sidecar hiện tại
2. một API server HTTP tương thích OpenAI được thiết kế cho các frontend chat chung

Browser bridge là bề mặt duy nhất hiện phủ được các điều khiển phiên đặc thù sidecar và các tiện ích mở rộng native của trình duyệt. API server sạch hơn, nhưng nó chưa đủ cho lần trích xuất đầu tiên nếu mục tiêu là giữ nguyên UX hiện tại.

### Bề mặt Browser Bridge hiện có

Bridge nằm trong `gateway/browser_bridge.py` và việc xử lý phiên gateway nằm trong `gateway/run.py`.

#### Route

- `GET /health`
- `GET /media`
- `POST /inject`
- `POST /session`

#### Xác thực

- bearer token qua `Authorization: Bearer <token>`
- hỗ trợ cũ với `X-Hermes-Bridge-Token`
- token thường được đọc từ `~/.hermes/browser_bridge_token`

#### Các action `/session` đáng chú ý

- `state`
- `inspect`
- `list`
- `reset`
- `interrupt`
- `send`
- `send_async`
- `tts`
- `transcribe_audio`
- `runtime_config_get`
- `runtime_config_save`
- `runtime_provider_models`
- `recall_search`
- `fetch_transcript`
- `fetch_pdf_text`
- `fetch_pdf_preview_info`

#### Kết luận thực tế

Đây là bề mặt thật mà phần mở rộng Hermes hiện tại phụ thuộc vào. Nó hiệu quả, nhưng cũng gắn sâu với nội bộ gateway, sổ phiên Hermes và các giả định UX sidecar cụ thể.

### Bề mặt API Server hiện có

API server nằm trong `gateway/platforms/api_server.py`.

#### Route

- `GET /health`
- `GET /v1/models`
- `POST /v1/chat/completions`
- `POST /v1/responses`
- `GET /v1/responses/{response_id}`
- `DELETE /v1/responses/{response_id}`

#### Xác thực và hành vi trình duyệt

- xác thực bearer token qua `API_SERVER_KEY`
- client trình duyệt cần allowlist CORS tường minh
- trạng thái hội thoại tồn tại cho Responses API qua lịch sử `response_id` được lưu

#### Kết luận thực tế

Bề mặt này sạch và hữu ích rộng rãi, nhưng nó chung chung. Nó phù hợp với Open WebUI và các client tương tự, không phải bản thay thế tức thì cho sidecar hôm nay nếu thiếu logic phiên cục bộ bổ sung.

### Sự gắn kết của phần mở rộng hiện tại

Phần mở rộng Hermes hiện có phụ thuộc vào browser bridge chứ không phải API server.

Bằng chứng từ nhánh nguồn:

- URL bridge mặc định trỏ tới `http://127.0.0.1:8765/inject`
- kiểm tra sức khoẻ của phần mở rộng dùng `GET /health` của bridge
- panel bên dùng `POST /session` với các giá trị `action` tuỳ chỉnh
- giao diện tuỳ chọn đọc và ghi URL bridge cùng token bridge
- các helper model và cấu hình runtime đi qua bridge, không qua API server

Điều này nghĩa là phần mở rộng hiện tại không trung tính với transport hôm nay.

### So sánh các lựa chọn

#### 1. Gắn kết Browser Bridge hiện tại

Ưu:

- gần với hành vi hiện tại nhất
- đã hỗ trợ các thao tác phiên đặc thù sidecar
- đã hỗ trợ transcript, PDF, TTS, STT và các luồng helper bối cảnh trang

Nhược:

- bề mặt action riêng tư và không ổn định
- gắn với nội bộ gateway và hành vi session store
- phần mở rộng phải hiểu các quy ước đặc thù Hermes

#### 2. Cách tiếp cận dựa trên API Server

Ưu:

- bề mặt công khai sạch hơn nhiều
- tương thích client chung
- dễ giải thích và kiểm thử hơn

Nhược:

- chưa đủ cho UX sidecar hiện tại nếu thiếu logic cục bộ bổ sung
- không có hợp đồng bối cảnh trang hay phiên sidecar bản địa
- thiếu ngữ nghĩa ngắt và kiểm tra sidecar hiện tại

#### 3. Kiến trúc Hybrid

Ưu:

- giữ tương thích hiện tại qua bridge
- tạo ranh giới công khai ổn định cho kho này
- chừa chỗ để chuyển dần các thao tác chat chung sang API server sau này

Nhược:

- thêm một lớp dịch thuật
- vẫn cần thiết kế cẩn thận để ngăn bridge rò rỉ vào hợp đồng phần mở rộng

### Khuyến nghị

Áp dụng kiến trúc hybrid.

Cụ thể:

- để phần mở rộng chỉ nói chuyện với service sidecar cục bộ
- định nghĩa giao thức sidecar ổn định trong kho này
- dùng browser bridge của Hermes làm adapter đầu tiên
- thêm adapter API server sau này khi trách nhiệm phiên và bối cảnh trang đã được sở hữu rõ ràng ở cục bộ

### Các mối ghép không ổn định hoặc riêng tư cần gọi rõ

- tên `action` của browser bridge thực chất là các động từ RPC riêng tư hôm nay
- ngữ nghĩa phiên sidecar phụ thuộc vào hành vi session-store của gateway Hermes
- `/media` expose các đường dẫn ảnh dựa trên hệ thống tệp qua các quy ước riêng của bridge
- lưu cấu hình runtime và khám phá model nhà cung cấp là các luồng tiện ích đặc thù gateway
- hình dạng payload bối cảnh trang được định hình bởi phần mở rộng hiện tại và các message builder của gateway thay vì một schema ngoài ổn định

---

## 🇬🇧 English

### Summary

Hermes Agent currently exposes two relevant surfaces for a browser sidecar:

1. a localhost browser bridge designed specifically for the current sidecar
2. an OpenAI-compatible HTTP API server designed for generic chat frontends

The browser bridge is the only surface that currently covers sidecar-specific session controls and browser-native extras. The API server is cleaner, but it is incomplete for a first extraction if the goal is to preserve the current UX.

### Existing Browser Bridge Surface

The bridge lives in `gateway/browser_bridge.py` and gateway session handling in `gateway/run.py`.

#### Routes

- `GET /health`
- `GET /media`
- `POST /inject`
- `POST /session`

#### Auth

- bearer token via `Authorization: Bearer <token>`
- legacy support for `X-Hermes-Bridge-Token`
- token usually read from `~/.hermes/browser_bridge_token`

#### Notable `/session` actions

- `state`
- `inspect`
- `list`
- `reset`
- `interrupt`
- `send`
- `send_async`
- `tts`
- `transcribe_audio`
- `runtime_config_get`
- `runtime_config_save`
- `runtime_provider_models`
- `recall_search`
- `fetch_transcript`
- `fetch_pdf_text`
- `fetch_pdf_preview_info`

#### Practical conclusion

This is the real surface the current Hermes browser extension depends on. It is productive, but it is also deeply coupled to gateway internals, Hermes session bookkeeping, and specific sidecar UX assumptions.

### Existing API Server Surface

The API server lives in `gateway/platforms/api_server.py`.

#### Routes

- `GET /health`
- `GET /v1/models`
- `POST /v1/chat/completions`
- `POST /v1/responses`
- `GET /v1/responses/{response_id}`
- `DELETE /v1/responses/{response_id}`

#### Auth and browser behavior

- bearer token auth via `API_SERVER_KEY`
- browser clients require explicit CORS allowlisting
- conversation state exists for Responses API through stored `response_id` history

#### Practical conclusion

This surface is clean and broadly useful, but it is generic. It is appropriate for Open WebUI and similar clients, not as a drop-in replacement for today's sidecar without additional local session logic.

### Current Extension Coupling

The existing Hermes extension depends on the browser bridge rather than the API server.

Evidence from the fork:

- default bridge URL points at `http://127.0.0.1:8765/inject`
- extension health checks use bridge `GET /health`
- side panel uses `POST /session` with custom `action` values
- options UI reads and writes bridge URL and bridge token
- runtime model and config helpers come through the bridge, not the API server

This means the current extension is not transport-agnostic today.

### Option Comparison

#### 1. Current Browser Bridge Coupling

Pros:

- closest to current behavior
- already supports sidecar-specific session operations
- already supports transcript, PDF, TTS, STT, and page-context helper flows

Cons:

- private and unstable action surface
- coupled to gateway internals and session store behavior
- extension must understand Hermes-specific conventions

#### 2. API-Server-Based Approach

Pros:

- much cleaner public surface
- generic client compatibility
- easier to explain and test

Cons:

- not enough for current sidecar UX without additional local logic
- no native page-context or sidecar-session contract
- missing current interrupt and sidecar inspection semantics

#### 3. Hybrid Architecture

Pros:

- preserves current compatibility through the bridge
- creates a stable public boundary for this repository
- leaves room to shift generic chat operations toward the API server later

Cons:

- one extra translation layer
- still needs deliberate design to prevent bridge leakage into the extension contract

### Recommendation

Adopt the hybrid architecture.

Specifically:

- make the extension talk only to a local sidecar service
- define a stable sidecar protocol in this repo
- use the Hermes browser bridge as the first adapter
- add an API-server adapter later when session and page-context responsibilities are clearly owned locally

### Unstable Or Private Seams To Call Out Explicitly

- browser bridge `action` names are effectively private RPC verbs today
- sidecar session semantics depend on Hermes gateway session-store behavior
- `/media` exposes filesystem-backed image paths through bridge-specific conventions
- runtime config save and provider model discovery are gateway-specific convenience flows
- page-context payload shape is shaped by the current extension and gateway message builders rather than a stable external schema
