"""Module entry point — `python -m hermes_browser_sidecar`.

VI: Điểm vào của module — cho phép chạy sidecar bằng
`python -m hermes_browser_sidecar` mà không cần cài đặt console script.
EN: Module entry point — allows running the sidecar with
`python -m hermes_browser_sidecar` without installing the console script.
"""

from hermes_browser_sidecar.cli import main


if __name__ == "__main__":
    raise SystemExit(main())

