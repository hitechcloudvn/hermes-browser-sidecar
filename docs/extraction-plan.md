# Extraction Plan / Kế hoạch trích xuất

## 🇻🇳 Tiếng Việt

### Giai đoạn 0: Điều tra và scaffold công khai

- công bố khuyến nghị kiến trúc
- định nghĩa ranh giới sidecar ổn định
- tạo gói backend tối thiểu
- tạo vỏ phần mở rộng MV3 tối thiểu
- giữ toàn bộ thao tác phiên ngoài phạm vi lần này

### Giai đoạn 1: Giao thức sidecar hậu thuẫn bởi bridge

- triển khai `GET /v1/session/state`
- triển khai `POST /v1/session/send`
- triển khai `POST /v1/session/reset`
- triển khai `POST /v1/session/interrupt`
- ánh xạ các đối tượng giao thức ổn định lên các action của Hermes bridge

### Giai đoạn 2: Đóng gói bối cảnh trình duyệt

- port việc chuẩn hoá bối cảnh trang vào các đối tượng yêu cầu do sidecar sở hữu
- quyết định phần trích xuất nào ở lại phần mở rộng và phần nào chuyển sang phía server
- thêm kiểm thử luồng tệp đính kèm và bản ghi

### Giai đoạn 3: Tích hợp API server

- giới thiệu adapter API server
- giữ quyền sở hữu phiên cục bộ trong service sidecar
- dùng cổng capability để định tuyến chat chung qua API server khi khả thi

### Giai đoạn 4: Siết chặt

- câu chuyện xác thực cho service sidecar cục bộ
- kiểm thử tích hợp với tiến trình Hermes đang chạy
- đóng gói và thiết lập môi trường phát triển
- tài liệu về các phiên bản Hermes được hỗ trợ và rủi ro tương thích đã biết

---

## 🇬🇧 English

### Phase 0: Investigation And Public Scaffold

- publish the architecture recommendation
- define the stable sidecar boundary
- create a minimal backend package
- create a minimal MV3 extension shell
- keep all session operations explicitly out of scope for now

### Phase 1: Bridge-Backed Sidecar Protocol

- implement `GET /v1/session/state`
- implement `POST /v1/session/send`
- implement `POST /v1/session/reset`
- implement `POST /v1/session/interrupt`
- map stable protocol objects onto Hermes bridge actions

### Phase 2: Browser Context Packaging

- port page-context normalization into sidecar-owned request objects
- decide which extraction stays in the extension and which moves server-side
- add attachment and transcript flow tests

### Phase 3: API Server Integration

- introduce an API-server adapter
- keep local session ownership in the sidecar service
- use capability gating to route generic chat through the API server when feasible

### Phase 4: Hardening

- auth story for local sidecar service
- integration tests against live Hermes processes
- packaging and developer setup
- documentation for supported Hermes versions and known compatibility risks
