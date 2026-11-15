"""Public sidecar protocol — sidecar-owned types and payload builders.

VI: Giao thức sidecar công khai — các kiểu do sidecar sở hữu và builder
payload. Định dạng dây là JSON snake_case. Cách đặt tên đặc thù phía trên
(camelCase của Hermes bridge, hình dạng Responses-API) nằm hoàn toàn trong
`transports/` và không bao giờ được rò rỉ ra bất kỳ thứ gì export từ gói này.
EN: Public sidecar protocol — sidecar-owned types and payload builders.
Wire format is snake_case JSON. Upstream-specific naming (Hermes bridge
camelCase, Responses-API shape) lives entirely inside `transports/` and
must never leak into anything exported from this package.
"""

from hermes_browser_sidecar.protocol.payloads import (
    PROTOCOL_VERSION,
    build_capabilities_payload,
    build_health_payload,
)
from hermes_browser_sidecar.protocol.types import (
    Capabilities,
    PageContext,
    SidecarError,
    SidecarMessage,
    SidecarProgress,
    SidecarSession,
)


__all__ = [
    "PROTOCOL_VERSION",
    "Capabilities",
    "PageContext",
    "SidecarError",
    "SidecarMessage",
    "SidecarProgress",
    "SidecarSession",
    "build_capabilities_payload",
    "build_health_payload",
]
