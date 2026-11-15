# TODO

## 🇻🇳 Tiếng Việt

### Giai đoạn 2 — Bối cảnh trình duyệt & tệp đính kèm
- Luồng tệp đính kèm / hình ảnh / bản ghi qua giao thức công khai (capability
  hiện đang false trên cả hai adapter).
- Xác nhận hình dạng phản hồi của bridge với `gateway/browser_bridge.py` và gỡ
  chú thích “captured-from-observation” trong `transports/bridge.py`.
- Xác nhận hình dạng output của Responses API (`output[*].content[*].text`) với
  nguồn Hermes API server và siết chặt `_extract_assistant_text`.

### Giai đoạn 3 — Ngang hàng API server
- Triển khai helper lấy bản ghi / xem trước PDF trên `api_server.py`.
- Thêm biến thể streaming của `send_message` cho Responses API.
- Lưu bền map `_sessions` của API server qua các lần khởi động lại (file hoặc sqlite).

### Giai đoạn 4 — Siết chặt
- Xác thực sidecar cục bộ: header shared-secret thương lượng qua phần mở rộng
  tại thời điểm cài đặt.
- Bộ kiểm thử tích hợp với tiến trình Hermes đang chạy.
- Đóng gói: phát hành dạng một binary duy nhất hoặc launcher cài được bằng pip.
- Tài liệu về các phiên bản Hermes được hỗ trợ và rủi ro tương thích.

---

## 🇬🇧 English

### Phase 2 — Browser context & attachments
- Attachments / image / transcript flow over the public protocol (capabilities
  currently false on both adapters).
- Confirm bridge response shape against `gateway/browser_bridge.py` and remove
  the captured-from-observation comment in `transports/bridge.py`.
- Confirm Responses API output shape (`output[*].content[*].text`) against the
  Hermes API server source and tighten `_extract_assistant_text`.

### Phase 3 — API server parity
- Implement transcript fetch / PDF preview helpers on `api_server.py`.
- Add a streaming variant of `send_message` for the Responses API.
- Persist the API-server `_sessions` map across restarts (file or sqlite).

### Phase 4 — Hardening
- Local sidecar auth: shared-secret header negotiated via the extension at
  install time.
- Integration test harness against a live Hermes process.
- Packaging: ship as a single binary or pip-installable launcher.
- Docs for supported Hermes versions and compatibility risks.
