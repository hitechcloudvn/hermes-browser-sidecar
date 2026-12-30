<p align="center"><img src="docs/presentation/images/banner-vi.png" alt="Hermes Browser Sidecar: Side panel Chrome cho Hermes Agent, đi qua một dịch vụ cục bộ"></p>

# Hermes Browser Sidecar

[English](README.md) · **Tiếng Việt**

Gồm hai phần: extension side panel cho Chrome và một dịch vụ HTTP nhỏ chạy trên máy. Bạn trò chuyện với Hermes về trang đang đọc, còn extension chỉ nói chuyện với dịch vụ ở `127.0.0.1:8787`. Extension không bao giờ thấy token hay tên action nội bộ của Hermes. Cần Python 3.10 trở lên; dịch vụ không cần thư viện ngoài.

**Showcase**: [tính năng, luồng xử lý, thành phần](docs/presentation/SHOWCASE.vi.md) · **Bài giới thiệu**: [PowerPoint](docs/presentation/hermes-browser-sidecar-vi.pptx), [PDF](docs/presentation/hermes-browser-sidecar-vi.pdf)

<p align="center"><img src="docs/presentation/images/features-vi.png" alt="Những gì đã chạy được: Chat ở side panel; Ngữ cảnh trang; Chế độ hybrid; Kiểm tra khả năng"></p>

## Cách hoạt động

<p align="center"><img src="docs/presentation/images/flow-vi.png" alt="Side panel → Sidecar → Adapter → Hermes → Side panel"></p>

## Kiến trúc

- **Giao thức công khai** (`python/src/hermes_browser_sidecar/protocol/`) -
  dataclass JSON snake_case. Đây là nguồn chuẩn cho những gì extension nhận được.
  Xem [docs/protocol.md](docs/protocol.md).
- **Adapter** (`python/src/hermes_browser_sidecar/transports/`) -
  nội bộ. Dịch các yêu cầu công khai thành lời gọi tới Hermes và chuẩn hoá phản hồi
  về kiểu công khai.
  - `bridge.py` nhắm tới endpoint action `/session` của Hermes browser bridge.
  - `api_server.py` nhắm tới Hermes OpenAI-compatible Responses API.
- **Service** (`service.py`): chọn adapter, gộp capability, định tuyến yêu cầu.
- **Server** (`server.py`): HTTP thuần: định tuyến, CORS, ánh xạ lỗi.

## Tính năng

- **Giao thức ổn định**: phần mở rộng chỉ nói chuyện với sidecar, không phụ thuộc nội bộ Hermes
- **Adapter bridge**: tương thích thực tế với browser bridge của Hermes Agent hôm nay
- **Adapter API server**: đường tích hợp chung qua OpenAI-compatible Responses API
- **Chế độ hybrid**: dò bridge trước, chuyển sang API server khi bridge tắt; capability là phần gộp của mọi adapter kết nối được
- **Bối cảnh trang**: đóng gói tiêu đề / URL / vùng chọn / văn bản trang từ trình duyệt
- **Không xác thực trên localhost**: chỉ bind `127.0.0.1` (xem Lưu ý bảo mật)

## Cài đặt

Từ mã nguồn (sidecar Python):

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

## Sử dụng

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
thị lỗi từ Hermes.

### Cấu hình

| Biến môi trường                   | Mặc định                         | Mô tả |
|-----------------------------------|----------------------------------|-------|
| `HERMES_SIDECAR_HOST`             | `127.0.0.1`                      | Host sidecar lắng nghe. |
| `HERMES_SIDECAR_PORT`             | `8787`                           | Cổng sidecar lắng nghe. |
| `HERMES_SIDECAR_TRANSPORT`        | `hybrid`                         | `bridge`, `api_server`, hoặc `hybrid`. |
| `HERMES_SIDECAR_BROWSER_LABEL`    | `Hermes Browser Sidecar`         | Định danh gửi tới bridge để định tuyến client. |
| `HERMES_BROWSER_BRIDGE_URL`       | `http://127.0.0.1:8765/inject`   | Địa chỉ Hermes browser bridge. |
| `HERMES_BROWSER_BRIDGE_TOKEN`     | (rỗng)                           | Bearer token của bridge. |
| `HERMES_API_SERVER_URL`           | `http://127.0.0.1:8642/v1`       | Địa chỉ Hermes API server. |
| `HERMES_API_SERVER_KEY`           | (rỗng)                           | Bearer token của API server. |
| `HERMES_API_SERVER_MODEL`         | `hermes`                         | Tên model truyền vào `/v1/responses`. |

### Chế độ hybrid

Ở chế độ hybrid, service dò bridge trước; nếu kết nối được thì định tuyến các lời
gọi phiên tới đó và coi API server là phương án dự phòng. Nếu bridge tắt, service dùng
adapter API server. Capability báo trên `/v1/capabilities` là phần gộp của mọi adapter
kết nối được, nên phần mở rộng có thể hiển thị tính năng ngay khi bất kỳ adapter nào
hỗ trợ.

## Lưu ý bảo mật

Sidecar **không có xác thực** trên cổng HTTP cục bộ. Chỉ nên
bind vào `127.0.0.1`. Xác thực là hạng mục Giai đoạn 4 - xem [TODO.md](TODO.md).

## Phát triển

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

- [docs/architecture.md](docs/architecture.md): khuyến nghị kiến trúc
- [docs/investigation.md](docs/investigation.md): khảo sát các giao diện của Hermes
- [docs/extraction-plan.md](docs/extraction-plan.md): kế hoạch tách theo giai đoạn
- [docs/protocol.md](docs/protocol.md): đặc tả giao thức công khai `/v1`

## Kiểm thử

```bash
python3 -m pytest tests/
```

## Giấy phép

MIT, xem [LICENSE](LICENSE). © 2026 HiTechCloud.VN.

## Kho mã nguồn

[![CI](https://github.com/hitechcloudvn/hermes-browser-sidecar/actions/workflows/ci.yml/badge.svg)](https://github.com/hitechcloudvn/hermes-browser-sidecar/actions/workflows/ci.yml)
[![Release](https://github.com/hitechcloudvn/hermes-browser-sidecar/actions/workflows/release.yml/badge.svg)](https://github.com/hitechcloudvn/hermes-browser-sidecar/actions/workflows/release.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

- GitHub: <https://github.com/hitechcloudvn/hermes-browser-sidecar>
- GitLab: <https://gitlab.com/hitechcloudvn/hermes-browser-sidecar>

## Tài liệu dự án

[Giấy phép](LICENSE) · [Chính sách bảo mật](SECURITY.md) · [Đóng góp](CONTRIBUTING.md) · [Quy tắc ứng xử](CODE_OF_CONDUCT.md) · [Hỗ trợ](SUPPORT.md)
