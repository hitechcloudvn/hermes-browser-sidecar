<p align="center"><img src="docs/presentation/images/banner-en.png" alt="Hermes Browser Sidecar: A Chrome side panel for Hermes Agent, with a local service in between"></p>

# Hermes Browser Sidecar

**English** · [Tiếng Việt](README.vi.md)

Two parts that work together: a Chrome side panel extension and a small local HTTP service. You chat with Hermes about the page you are reading, and the extension only talks to the service on `127.0.0.1:8787`. It never sees Hermes tokens or internal action names. Needs Python 3.10 or newer; the service has no dependencies.

**Showcase**: [features, flow, components](docs/presentation/SHOWCASE.md) · **Overview deck**: [PowerPoint](docs/presentation/hermes-browser-sidecar-en.pptx), [PDF](docs/presentation/hermes-browser-sidecar-en.pdf)

<p align="center"><img src="docs/presentation/images/features-en.png" alt="What works today: Side panel chat; Page context; Hybrid mode; Capability check"></p>

## How it works

<p align="center"><img src="docs/presentation/images/flow-en.png" alt="Side panel → Sidecar → Adapter → Hermes → Side panel"></p>

## Architecture

- **Public protocol** (`python/src/hermes_browser_sidecar/protocol/`) -
  snake_case JSON dataclasses. Single source of truth for what extensions see.
  See [docs/protocol.md](docs/protocol.md).
- **Transport adapters** (`python/src/hermes_browser_sidecar/transports/`) -
  internal. Translate public requests into upstream calls and normalize
  upstream responses back into public types.
  - `bridge.py` targets the Hermes browser bridge `/session` action endpoint.
  - `api_server.py` targets the Hermes OpenAI-compatible Responses API.
- **Service** (`service.py`): owns adapter selection, capability union,
  request routing.
- **Server** (`server.py`): pure HTTP: routing, CORS, error mapping.

## Features

- **Stable protocol**: the extension only talks to the sidecar, never to Hermes internals
- **Bridge adapter**: practical compatibility with today's Hermes Agent browser bridge
- **API server adapter**: generic integration path via the OpenAI-compatible Responses API
- **Hybrid mode**: probes the bridge first, falls back to the API server when the bridge is down; capabilities are the union of every reachable adapter
- **Page context**: packages title / URL / selection / page text from the browser
- **No auth on localhost**: keep it bound to `127.0.0.1` (see the security note)

## Install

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

## Usage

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

### Configuration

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

### Hybrid mode

In hybrid mode the service probes the bridge first; if reachable, it routes
session calls there and treats the API server as a fallback. If the bridge is
down, it falls back to the API server adapter. Capabilities reported on
`/v1/capabilities` are the union of all reachable adapters, so the extension
can render features as soon as any adapter supports them.

## Development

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

- [docs/architecture.md](docs/architecture.md): architecture recommendation
- [docs/investigation.md](docs/investigation.md): Hermes surface investigation
- [docs/extraction-plan.md](docs/extraction-plan.md): phased extraction plan
- [docs/protocol.md](docs/protocol.md): public `/v1` protocol specification

## Security note

The sidecar has **no authentication** on its local HTTP surface. It is meant
to bind to `127.0.0.1` only. Auth is a Phase 4 item - see [TODO.md](TODO.md).

## Tests

```bash
python3 -m pytest tests/
```

## License

MIT, see [LICENSE](LICENSE). © 2026 HiTechCloud.VN.

## Repositories

[![CI](https://github.com/hitechcloudvn/hermes-browser-sidecar/actions/workflows/ci.yml/badge.svg)](https://github.com/hitechcloudvn/hermes-browser-sidecar/actions/workflows/ci.yml)
[![Release](https://github.com/hitechcloudvn/hermes-browser-sidecar/actions/workflows/release.yml/badge.svg)](https://github.com/hitechcloudvn/hermes-browser-sidecar/actions/workflows/release.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

- GitHub: <https://github.com/hitechcloudvn/hermes-browser-sidecar>
- GitLab: <https://gitlab.com/hitechcloudvn/hermes-browser-sidecar>

## Project documents

[License](LICENSE) · [Security policy](SECURITY.md) · [Contributing](CONTRIBUTING.md) · [Code of conduct](CODE_OF_CONDUCT.md) · [Support](SUPPORT.md)
