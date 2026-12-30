<p align="center"><img src="images/banner-vi.png" alt="Hermes Browser Sidecar"></p>

# Showcase: Hermes Browser Sidecar

[English](SHOWCASE.md) · **Tiếng Việt** · [Về README](../../README.vi.md)

Side panel Chrome cho Hermes Agent, đi qua một dịch vụ cục bộ.

Tải về: [PowerPoint](hermes-browser-sidecar-vi.pptx) · [PDF](hermes-browser-sidecar-vi.pdf)

## Vì sao cần dịch vụ ở giữa

| Trước đây | Với dự án này |
| --- | --- |
| Extension gắn chặt với nội bộ Hermes sẽ hỏng khi cập nhật | Dùng một giao thức /v1 có tài liệu |
| Token để trong extension trình duyệt có thể bị lộ | Bearer token chỉ nằm ở dịch vụ cục bộ |
| Có nhiều cách để kết nối tới Hermes | Adapter chuyển đổi cho browser bridge hoặc API server |

## Những gì đã chạy được

<img src="images/features-vi.png" alt="Chat ở side panel; Ngữ cảnh trang; Chế độ hybrid; Kiểm tra khả năng">

## Một câu hỏi về trang đang mở

<img src="images/flow-vi.png" alt="Side panel → Sidecar → Adapter → Hermes → Side panel">

## Kho gồm những gì

| Thành phần | Nhiệm vụ |
| --- | --- |
| extension/ | Side panel Manifest V3 cho Chrome |
| protocol/ | Kiểu yêu cầu và phản hồi công khai |
| transports/ | Adapter: bridge.py và api_server.py |
| server.py, service.py | Đường dẫn HTTP, chọn adapter và ánh xạ lỗi |
| docs/ | Giao thức, kiến trúc, khảo sát và kế hoạch |

## Chạy thử

1. Cài gói Python rồi chạy hermes-browser-sidecar serve
2. Kiểm tra /health và /v1/capabilities
3. Nạp thư mục extension/ vào Chrome và mở một trang bình thường

```bash
# clone this repository first
cd hermes-browser-sidecar
python3 -m pip install -e .

hermes-browser-sidecar serve
curl -sS http://127.0.0.1:8787/health

# Chrome: chrome://extensions > Load unpacked > extension/
```

## Giới hạn hiện tại

- **Không có xác thực.** Chỉ để dịch vụ ở 127.0.0.1; xác thực cục bộ nằm ở giai đoạn 4
- **Chưa có đính kèm và streaming.** Cả hai vẫn nằm trong TODO
- **Chưa thử với Hermes thật.** Test dùng bản giả lập; định dạng phản hồi của bridge lấy từ quan sát
- **Quyền đọc trang rộng.** Extension xin quyền trên mọi trang để đọc nội dung

## Xem trước bài giới thiệu

[<img src="images/deck-vi.png" alt="Xem trước bài giới thiệu">](hermes-browser-sidecar-vi.pdf)
