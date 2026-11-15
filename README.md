<div align="center">

# hermes-browser-sidecar

**Sidecar trình duyệt cho Hermes Agent — giao thức HTTP cục bộ ổn định cùng các adapter chuyển tiếp khả năng cắm thêm**

**Browser sidecar for Hermes Agent — a stable local HTTP protocol plus pluggable transport adapters**

[![CI](https://github.com/hitechcloudvn/hermes-browser-sidecar/actions/workflows/ci.yml/badge.svg)](https://github.com/hitechcloudvn/hermes-browser-sidecar/actions/workflows/ci.yml)
[![Release](https://github.com/hitechcloudvn/hermes-browser-sidecar/actions/workflows/release.yml/badge.svg)](https://github.com/hitechcloudvn/hermes-browser-sidecar/actions/workflows/release.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Made in Vietnam](https://img.shields.io/badge/Made%20in-Vietnam-DA251D?style=flat-square)](https://hitechcloud.vn)

**Tiếng Việt** | **English**

[GitHub](https://github.com/hitechcloudvn/hermes-browser-sidecar) · [GitLab](https://gitlab.com/hitechcloudvn/hermes-browser-sidecar)

</div>

---

## 🇻🇳 Tiếng Việt

### Giới thiệu

`hermes-browser-sidecar` sở hữu một giao thức HTTP cục bộ ổn định cho panel bên của trình duyệt Hermes, kèm theo các adapter chuyển tiếp (transport adapter) có thể cắm thêm để dịch giao thức đó thành các lời gọi tới Hermes phía trên.

Phần mở rộng trình duyệt chỉ giao tiếp với sidecar (`http://127.0.0.1:8787` theo mặc định). Nó không bao giờ nói chuyện trực tiếp với Hermes, không biết tên các action của Hermes bridge, và không bao giờ thấy bearer token của Hermes.

### Kiến trúc

- **Giao thức công khai** (`python/src/hermes_browser_sidecar/protocol/`) —
  dataclass JSON snake_case. Nguồn sự thật duy nhất cho những gì phần mở rộng thấy.
  Xem [docs/protocol.md](docs/protocol.md).
- **Adapter chuyển tiếp** (`python/src/hermes_browser_sidecar/transports/`) —
  nội bộ. Dịch các yêu cầu công khai thành lời gọi phía trên và chuẩn hoá phản hồi
  phía trên về kiểu công khai.
  - `bridge.py` nhắm tới endpoint action `/session` của Hermes browser bridge.
  - `api_server.py` nhắm tới Hermes OpenAI-compatible Responses API.
- **Service** (`service.py`) — sở hữu việc chọn adapter, hợp nhất capability, định tuyến yêu cầu.
- **Server** (`server.py`) — HTTP thuần: định tuyến, CORS, ánh xạ lỗi.

### Tính năng

- **Giao thức ổn định** — phần mở rộng chỉ nói chuyện với sidecar, không phụ thuộc nội bộ Hermes
- **Adapter bridge** — tương thích thực tế với browser bridge của Hermes Agent hôm nay
- **Adapter API server** — đường tích hợp chung qua OpenAI-compatible Responses API
- **Chế độ hybrid** — tự dò bridge trước, tự rơi về API server khi bridge tắt; capability là hợp của mọi adapter với tới được
- **Bối cảnh trang** — đóng gói tiêu đề / URL / vùng chọn / văn bản trang từ trình duyệt
- **Không xác thực trên localhost** — buộc bind `127.0.0.1` (xem mục Bảo mật)

### Cài đặt

Đóng gói nguồn (Python sidecar):

```bash
git clone https://github.com/hitechcloudvn/hermes-browser-sidecar.git
cd hermes-browser-sidecar
python3 -m pip install -e .
```

Chạy trực tiếp từ nguồn (không cần cài):

```bash
PYTHONPATH=python/src python3 -m hermes_browser_sidecar print-config
PYTHONPATH=python/src python3 -m hermes_browser_sidecar probe
PYTHONPATH=python/src python3 -m hermes_browser_sidecar serve
```

Sau khi cài đặt có thể dùng lệnh:

```bash
hermes-browser-sidecar serve
```

### Sử dụng

1. Khởi động sidecar: `hermes-browser-sidecar serve`
2. Kiểm tra nhanh (smoke):
   ```bash
   curl -sS http://127.0.0.1:8787/health | python3 -m json.tool
   curl -sS http://127.0.0.1:8787/v1/capabilities | python3 -m json.tool
   curl -sS 'http://127.0.0.1:8787/v1/session/state?session_id=panel-1' \
     | python3 -m json.tool
   ```
3. Cài phần mở rộng:
   1. `chrome://extensions` → bật **Developer mode / Chế độ nhà phát triển**
   2. **Load unpacked / Tải gói đã giải nén** → chọn thư mục `extension/`
   3. Nhấp vào biểu tượng phần mở rộng để mở panel bên.
   4. Truy cập một trang bình thường (phần mở rộng dùng `chrome.scripting` để đọc
      văn bản / vùng chọn của trang; nó không thể inject vào trang `chrome://`).

Phần mở rộng tự gọi `/v1/capabilities` và chỉ hiển thị tính năng được bật; nếu
adapter đang hoạt động dò lỗi, send/reset/interrupt trả về 502 và panel bên hiển
thị lỗi từ phía trên.

#### Cấu hình

| Biến môi trường                   | Mặc định                         | Mô tả |
|-----------------------------------|----------------------------------|-------|
| `HERMES_SIDECAR_HOST`             | `127.0.0.1`                      | Host sidecar lắng nghe. |
| `HERMES_SIDECAR_PORT`             | `8787`                           | Cổng sidecar lắng nghe. |
| `HERMES_SIDECAR_TRANSPORT`        | `hybrid`                         | `bridge`, `api_server`, hoặc `hybrid`. |
| `HERMES_SIDECAR_BROWSER_LABEL`    | `Hermes Browser Sidecar`         | Định danh gửi tới bridge để định tuyến client. |
| `HERMES_BROWSER_BRIDGE_URL`       | `http://127.0.0.1:8765/inject`   | Cơ sở Hermes browser bridge. |
| `HERMES_BROWSER_BRIDGE_TOKEN`     | (rỗng)                           | Bearer token của bridge. |
| `HERMES_API_SERVER_URL`           | `http://127.0.0.1:8642/v1`       | Cơ sở Hermes API server. |
| `HERMES_API_SERVER_KEY`           | (rỗng)                           | Bearer token của API server. |
| `HERMES_API_SERVER_MODEL`         | `hermes`                         | Tên model truyền vào `/v1/responses`. |

#### Chế độ hybrid

Ở chế độ hybrid, service dò bridge trước; nếu với tới được, nó định tuyến các lời
gọi phiên tới đó và coi API server là phương án dự phòng. Nếu bridge tắt, nó rơi
về adapter API server. Capability báo trên `/v1/capabilities` là hợp của mọi adapter
với tới được, nên phần mở rộng có thể hiển thị tính năng ngay khi bất kỳ adapter nào
hỗ trợ.

### Lưu ý bảo mật

Sidecar **không có xác thực** trên bề mặt HTTP cục bộ của nó. Nó chỉ nên được
bind vào `127.0.0.1`. Xác thực là hạng mục Giai đoạn 4 — xem [TODO.md](TODO.md).

### Phát triển

Bố cục kho lưu trữ:

```text
.
├── docs/                # giao thức + tài liệu kiến trúc
├── extension/           # MV3 side panel client
├── python/src/hermes_browser_sidecar/
│   ├── protocol/        # kiểu sidecar công khai
│   ├── transports/      # adapter nội bộ (bridge, api_server)
│   ├── server.py        # HTTP + CORS + ánh xạ lỗi
│   └── service.py       # chọn hybrid + handler có kiểu
├── tests/               # pytest + fake + fixture
└── TODO.md
```

Tài liệu thiết kế:

- [docs/architecture.md](docs/architecture.md) — khuyến nghị kiến trúc
- [docs/investigation.md](docs/investigation.md) — điều tra bề mặt Hermes
- [docs/extraction-plan.md](docs/extraction-plan.md) — kế hoạch trích xuất theo giai đoạn
- [docs/protocol.md](docs/protocol.md) — đặc tả giao thức công khai `/v1`

### Kiểm thử

```bash
python3 -m pytest tests/
```

### Giấy phép

MIT — xem [LICENSE](LICENSE). © 2026 HiTechCloud.VN.

---

## 🇬🇧 English

### Overview

`hermes-browser-sidecar` owns a stable local HTTP protocol for the Hermes
browser side panel, plus pluggable transport adapters that translate that
protocol into upstream Hermes calls.

The browser extension only ever talks to the sidecar (`http://127.0.0.1:8787`
by default). It never speaks to Hermes directly, never knows Hermes bridge
action names, and never sees Hermes bearer tokens.

### Architecture

- **Public protocol** (`python/src/hermes_browser_sidecar/protocol/`) —
  snake_case JSON dataclasses. Single source of truth for what extensions see.
  See [docs/protocol.md](docs/protocol.md).
- **Transport adapters** (`python/src/hermes_browser_sidecar/transports/`) —
  internal. Translate public requests into upstream calls and normalize
  upstream responses back into public types.
  - `bridge.py` targets the Hermes browser bridge `/session` action endpoint.
  - `api_server.py` targets the Hermes OpenAI-compatible Responses API.
- **Service** (`service.py`) — owns adapter selection, capability union,
  request routing.
- **Server** (`server.py`) — pure HTTP: routing, CORS, error mapping.

### Features

- **Stable protocol** — the extension only talks to the sidecar, never to Hermes internals
- **Bridge adapter** — practical compatibility with today's Hermes Agent browser bridge
- **API server adapter** — generic integration path via the OpenAI-compatible Responses API
- **Hybrid mode** — probes the bridge first, falls back to the API server when the bridge is down; capabilities are the union of every reachable adapter
- **Page context** — packages title / URL / selection / page text from the browser
- **No auth on localhost** — must bind to `127.0.0.1` (see Security)

### Install

From source (Python sidecar):

```bash
git clone https://github.com/hitechcloudvn/hermes-browser-sidecar.git
cd hermes-browser-sidecar
python3 -m pip install -e .
```

Run directly from source (no install):

```bash
PYTHONPATH=python/src python3 -m hermes_browser_sidecar print-config
PYTHONPATH=python/src python3 -m hermes_browser_sidecar probe
PYTHONPATH=python/src python3 -m hermes_browser_sidecar serve
```

After installing, the console command is available:

```bash
hermes-browser-sidecar serve
```

### Usage

1. Start the sidecar: `hermes-browser-sidecar serve`
2. Smoke check:
   ```bash
   curl -sS http://127.0.0.1:8787/health | python3 -m json.tool
   curl -sS http://127.0.0.1:8787/v1/capabilities | python3 -m json.tool
   curl -sS 'http://127.0.0.1:8787/v1/session/state?session_id=panel-1' \
     | python3 -m json.tool
   ```
3. Install the extension:
   1. `chrome://extensions` → enable **Developer mode**
   2. **Load unpacked** → select the `extension/` directory
   3. Click the extension action to open the side panel.
   4. Visit a regular page (the extension uses `chrome.scripting` to read page
      text/selection; it cannot inject into `chrome://` pages).

The extension auto-fetches `/v1/capabilities` and renders only enabled
features; if the active adapter probe fails, send/reset/interrupt return 502
and the side panel shows the upstream error.

#### Configuration

| Env var                          | Default                          | Description |
|----------------------------------|----------------------------------|-------------|
| `HERMES_SIDECAR_HOST`            | `127.0.0.1`                      | Sidecar listen host. |
| `HERMES_SIDECAR_PORT`            | `8787`                           | Sidecar listen port. |
| `HERMES_SIDECAR_TRANSPORT`       | `hybrid`                         | `bridge`, `api_server`, or `hybrid`. |
| `HERMES_SIDECAR_BROWSER_LABEL`   | `Hermes Browser Sidecar`         | Identifier sent to the bridge for client routing. |
| `HERMES_BROWSER_BRIDGE_URL`      | `http://127.0.0.1:8765/inject`   | Hermes browser bridge base. |
| `HERMES_BROWSER_BRIDGE_TOKEN`    | (empty)                          | Bridge bearer token. |
| `HERMES_API_SERVER_URL`          | `http://127.0.0.1:8642/v1`       | Hermes API server base. |
| `HERMES_API_SERVER_KEY`          | (empty)                          | API server bearer token. |
| `HERMES_API_SERVER_MODEL`        | `hermes`                         | Model name passed to `/v1/responses`. |

#### Hybrid mode

In hybrid mode the service probes the bridge first; if reachable, it routes
session calls there and treats the API server as a fallback. If the bridge is
down, it falls back to the API server adapter. Capabilities reported on
`/v1/capabilities` are the union of all reachable adapters, so the extension
can render features as soon as any adapter supports them.

### Development

Repository layout:

```text
.
├── docs/                # protocol + architecture docs
├── extension/           # MV3 side panel client
├── python/src/hermes_browser_sidecar/
│   ├── protocol/        # public sidecar types
│   ├── transports/      # internal adapters (bridge, api_server)
│   ├── server.py        # HTTP + CORS + error mapping
│   └── service.py       # hybrid selection + typed handlers
├── tests/               # pytest suites + fakes + fixtures
└── TODO.md
```

Design docs:

- [docs/architecture.md](docs/architecture.md) — architecture recommendation
- [docs/investigation.md](docs/investigation.md) — Hermes surface investigation
- [docs/extraction-plan.md](docs/extraction-plan.md) — phased extraction plan
- [docs/protocol.md](docs/protocol.md) — public `/v1` protocol specification

### Security note

The sidecar has **no authentication** on its local HTTP surface. It is meant
to bind to `127.0.0.1` only. Auth is a Phase 4 item — see [TODO.md](TODO.md).

### Tests

```bash
python3 -m pytest tests/
```

### License

MIT — see [LICENSE](LICENSE). © 2026 HiTechCloud.VN.
