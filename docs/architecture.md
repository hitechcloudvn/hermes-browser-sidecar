# Architecture Recommendation / Khuyến nghị kiến trúc

## 🇻🇳 Tiếng Việt

### Hướng đi đã chọn

Nhắm tới kiến trúc hybrid:

- phần mở rộng chỉ nói chuyện với một service `hermes-browser-sidecar` cục bộ
- service đó exposes một giao thức sidecar ổn định thuộc sở hữu của kho này
- adapter cụ thể đầu tiên dùng browser bridge hiện có của Hermes Agent để tương thích thực tế
- adapter sau này có thể dùng Hermes Agent OpenAI-compatible API server khi không cần browser bridge

Điều này giữ cho client phía người dùng đơn giản trong khi ngăn nội bộ gateway Hermes trở thành hợp đồng trình duyệt công khai.

### Vì sao không gắn thẳng vào Browser Bridge hiện tại

Browser bridge hiện tại của Hermes khá hiệu quả, nhưng nó gắn chặt với nội bộ phiên gateway và các chuỗi action đặc thù của sidecar. Phần mở rộng hiện tại phụ thuộc vào các route và action tuỳ chỉnh như:

- `POST /inject`
- `POST /session`
- `action=state|inspect|list|reset|interrupt|send|send_async`
- `action=tts|transcribe_audio|runtime_config_get|runtime_config_save|runtime_provider_models|recall_search`

Bề mặt đó không trung tính với transport. Nó còn đóng gói trực tiếp quy tắc đóng gói bối cảnh trang hiện tại và quy tắc phiên sidecar vào mã gateway Hermes.

### Vì sao không gắn thẳng vào API server tương thích OpenAI

Hermes API server là mối ghép tích hợp dài hạn sạch hơn, nhưng hiện nó cung cấp các bề mặt chat agent chung thay vì bề mặt browser-sidecar. Nó hỗ trợ:

- `POST /v1/chat/completions`
- `POST /v1/responses`
- `GET /v1/models`
- `GET /health`

Điều đó hữu ích cho các giao diện chat chung, nhưng chưa đủ cho UX sidecar hiện tại. Các mảnh còn thiếu gồm:

- khám phá và reset phiên browser-sidecar tường minh
- ngữ nghĩa ngắt (interrupt) gắn với panel bên
- quy tắc đóng gói bối cảnh trang
- luồng media và bản ghi (transcript)
- các helper cấu hình runtime mà phần mở rộng Hermes đang dùng

### Ranh giới ổn định cho kho này

Ranh giới công khai cho kho này nên là một giao thức HTTP cục bộ nhỏ mà phần mở rộng có thể tin tưởng bất kể transport Hermes phía trên là gì:

- `GET /health`
- `GET /v1/capabilities`
- tương lai `GET /v1/session/state`
- tương lai `POST /v1/session/send`
- tương lai `POST /v1/session/reset`
- tương lai `POST /v1/session/interrupt`

Phần mở rộng nên hiển thị dựa trên capability được khai báo thay vì giả định các tính năng chỉ có ở bridge.

### Phân chia sở hữu

#### Phần mở rộng

- vẽ giao diện panel bên
- thu thập tín hiệu từ trình duyệt
- gửi yêu cầu sidecar tới service sidecar cục bộ
- tránh nhúng tên action đặc thù Hermes hay quy ước xác thực bridge

#### Service Sidecar cục bộ

- expose giao thức ổn định cho phần mở rộng
- chuẩn hoá cấu hình và báo cáo capability
- dịch yêu cầu sidecar thành lời gọi transport Hermes phía trên
- giữ token và chi tiết transport đặc thù Hermes ở xa phần mở rộng khi khả thi

#### Adapter Hermes

- adapter `bridge`: tương thích bridge-first với hành vi sidecar Hermes hôm nay
- adapter `api_server`: đường tích hợp Hermes chung trong tương lai
- chế độ `hybrid`: định tuyến theo capability, bridge cho các thao tác chỉ sidecar có, API server khi chat chung là đủ

### Phạm vi triển khai hiện tại

Scaffold này chỉ triển khai:

- nạp cấu hình
- logic dò upstream
- một service sidecar nhỏ với `health` và `capabilities`
- một phần mở rộng MV3 tối thiểu gọi các endpoint đó

Nó chưa triển khai transport phiên đầy đủ.

---

## 🇬🇧 English

### Chosen Direction

Target a hybrid architecture:

- the extension talks only to a local `hermes-browser-sidecar` service
- that service exposes a stable sidecar protocol owned by this repository
- the first concrete adapter uses Hermes Agent's existing browser bridge for practical compatibility
- a later adapter can use Hermes Agent's OpenAI-compatible API server where the browser bridge is not required

This keeps the user-facing client simple while preventing Hermes gateway internals from becoming the public browser contract.

### Why Not Bind Directly To The Current Browser Bridge

The current Hermes browser bridge is productive, but it is tightly coupled to gateway session internals and sidecar-specific action strings. The current extension depends on custom routes and actions such as:

- `POST /inject`
- `POST /session`
- `action=state|inspect|list|reset|interrupt|send|send_async`
- `action=tts|transcribe_audio|runtime_config_get|runtime_config_save|runtime_provider_models|recall_search`

That surface is not transport-neutral. It also bakes current page-context packaging and sidecar session rules directly into Hermes gateway code.

### Why Not Bind Directly To The OpenAI-Compatible API Server

The Hermes API server is a cleaner long-term integration seam, but it currently provides generic agent chat surfaces rather than browser-sidecar surfaces. It supports:

- `POST /v1/chat/completions`
- `POST /v1/responses`
- `GET /v1/models`
- `GET /health`

That is useful for generic chat UIs, but not enough by itself for the current sidecar UX. Missing pieces include:

- explicit browser-sidecar session discovery and reset
- interrupt semantics tied to the side panel
- page-context bundling rules
- media and transcript helper flows
- runtime config helpers currently used by the Hermes extension

### Stable Boundary For This Repo

The public boundary for this repo should be a small local HTTP protocol that the extension can trust regardless of the upstream Hermes transport:

- `GET /health`
- `GET /v1/capabilities`
- future `GET /v1/session/state`
- future `POST /v1/session/send`
- future `POST /v1/session/reset`
- future `POST /v1/session/interrupt`

The extension should render based on declared capabilities instead of assuming bridge-only features exist.

### Ownership Split

#### Extension

- render side-panel UI
- collect browser-local signals
- send sidecar requests to the local sidecar service
- avoid embedding Hermes-specific action names or bridge auth conventions

#### Local Sidecar Service

- expose a stable protocol for the extension
- normalize config and capability reporting
- translate sidecar requests into upstream Hermes transport calls
- keep Hermes-specific tokens and transport details out of the extension where practical

#### Hermes Adapters

- `bridge` adapter: bridge-first compatibility with today's Hermes sidecar behavior
- `api_server` adapter: future generic Hermes integration path
- `hybrid` mode: capability-driven routing, bridge for sidecar-only operations, API server where generic chat suffices

### Current Implementation Scope

This scaffold only implements:

- configuration loading
- upstream probe logic
- a tiny sidecar service with `health` and `capabilities`
- a minimal MV3 extension that exercises those endpoints

It does not implement full session transport yet.
