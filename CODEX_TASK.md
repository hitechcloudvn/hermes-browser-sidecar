# Codex task: hermes-browser-sidecar investigation + scaffold

## 🇻🇳 Tiếng Việt

Bối cảnh:
- Kho đích: https://github.com/hitechcloudvn/hermes-browser-sidecar
- Nhánh nguồn cần khảo sát: /tmp/hermes-agent-main
- Các đường dẫn nguồn liên quan:
  - /tmp/hermes-agent-main/browser-extension/
  - /tmp/hermes-agent-main/gateway/browser_bridge.py
  - /tmp/hermes-agent-main/gateway/platforms/api_server.py
  - /tmp/hermes-agent-main/browser-extension/README.md
  - /tmp/hermes-agent-main/README.md
  - /tmp/hermes-agent-main/website/docs/user-guide/messaging/open-webui.md

Mục tiêu:
Tạo scaffold công khai ban đầu cho dự án di động `hermes-browser-sidecar`, kết hợp:
1. phần mở rộng trình duyệt (Chrome/Chromium MV3 side panel client), và
2. module/service Python cho local bridge / tích hợp Hermes.

Câu hỏi nghiên cứu chính:
- Với kiến trúc hiện có của Hermes Agent, dự án này nên nhắm vào:
  - khuôn mẫu browser bridge hiện có,
  - API server tương thích OpenAI,
  - hay đường lai (hybrid) nơi phần mở rộng không phụ thuộc transport nhưng backend đầu tiên dùng bridge hôm nay?

Cần làm:
1. Khảo sát nhánh nguồn và tóm tắt các bề mặt API / transport hiện có liên quan đến browser sidecar.
2. Viết tài liệu khuyến nghị so sánh:
   - sự gắn kết browser bridge hiện tại,
   - cách tiếp cận dựa trên API server,
   - kiến trúc hybrid.
3. Dựng scaffold cho kho này theo đường khuyến nghị, nhưng giữ triển khai bảo thủ.
4. KHÔNG cố gắng port toàn bộ sidecar lần này. Lần chạy này chỉ dành cho điều tra, cấu trúc và mã khởi đầu.

Kết quả mong đợi:
- `README.md`
- `docs/architecture.md`
- `docs/investigation.md`
- `docs/extraction-plan.md`
- bố cục thư mục khởi đầu hợp lý, đại khái như:
  - `extension/`
  - `python/` hoặc `packages/python/hermes_browser_sidecar/`
- scaffold đóng gói Python tối thiểu
- scaffold phần mở rộng trình duyệt tối thiểu hoặc sao chép manifest/tài sản nền tảng chỉ khi thực sự phù hợp
- `TODO.md` với các bước cụ thể tiếp theo

Ràng buộc:
- Ưu tiên sự rõ ràng hơn là giả vờ việc trích xuất đã xong.
- Gọi rõ các mối ghép riêng tư/không ổn định của Hermes.
- Nếu sao chép tài liệu nguồn, giữ ở mức tối thiểu và ghi rõ nguồn gốc.
- Không push gì cả.
- Có thể commit cục bộ nếu hữu ích, nhưng không bắt buộc.

Thiên hướng quyết định:
- Hiện chúng tôi nghi ngờ kiến trúc dài hạn đúng là hybrid thiên về:
  - phần mở rộng như client “ngu”,
  - ranh giới giao thức sidecar/backend ổn định,
  - dần dùng Hermes API server khi khả thi,
  - nhưng vẫn tương thích thực tế với browser bridge và nội bộ gateway hôm nay.

Khi xong:
- để kho ở trạng thái scaffold dễ đọc
- in tóm tắt ngắn về những gì đã tạo và khuyến nghị kiến trúc đã chọn

---

## 🇬🇧 English

Context:
- Target repo: https://github.com/hitechcloudvn/hermes-browser-sidecar
- Source fork to inspect: /tmp/hermes-agent-main
- Relevant source paths:
  - /tmp/hermes-agent-main/browser-extension/
  - /tmp/hermes-agent-main/gateway/browser_bridge.py
  - /tmp/hermes-agent-main/gateway/platforms/api_server.py
  - /tmp/hermes-agent-main/browser-extension/README.md
  - /tmp/hermes-agent-main/README.md
  - /tmp/hermes-agent-main/website/docs/user-guide/messaging/open-webui.md

Goal:
Create an initial public scaffold for a portable project called `hermes-browser-sidecar` that combines:
1. a browser extension (Chrome/Chromium MV3 side panel client), and
2. a Python backend module/service for the local bridge / Hermes integration.

Primary research question:
- Given Hermes Agent’s existing architecture, should this project target:
  - the existing browser bridge pattern,
  - the OpenAI-compatible API server,
  - or a hybrid path where the extension is transport-agnostic but the first backend uses today’s bridge?

What to do:
1. Inspect the source fork and summarize the actual existing API / transport surfaces relevant to a browser sidecar.
2. Produce a recommendation doc that compares:
   - current browser bridge coupling,
   - API-server-based approach,
   - hybrid architecture.
3. Scaffold this repo for the recommended path, but keep the implementation conservative.
4. Do NOT try to fully port the whole sidecar yet. This run is for investigation, structure, and starter code only.

Expected outputs:
- `README.md`
- `docs/architecture.md`
- `docs/investigation.md`
- `docs/extraction-plan.md`
- a sane starter directory layout, probably something like:
  - `extension/`
  - `python/` or `packages/python/hermes_browser_sidecar/`
- minimal Python packaging scaffold
- minimal browser extension scaffold or copied baseline manifest/assets only if clearly appropriate
- `TODO.md` with next concrete steps

Constraints:
- Prefer clarity over pretending the extraction is already solved.
- Call out unstable/private Hermes integration seams explicitly.
- If you copy source material, keep it minimal and note provenance.
- Do not push anything.
- You may make local commits if useful, but it is not required.

Decision bias:
- We currently suspect the right long-term architecture is a hybrid leaning toward:
  - extension as dumb client,
  - stable sidecar protocol/backend boundary,
  - eventual use of Hermes API server where feasible,
  - but practical compatibility with today’s browser bridge and gateway internals.

When done:
- leave the repo in a readable scaffolded state
- print a short summary of what you created and the chosen architecture recommendation
