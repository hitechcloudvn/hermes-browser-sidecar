<p align="center"><img src="images/banner-en.png" alt="Hermes Browser Sidecar"></p>

# Hermes Browser Sidecar: showcase

**English** · [Tiếng Việt](SHOWCASE.vi.md) · [Back to README](../../README.md)

A Chrome side panel for Hermes Agent, with a local service in between.

Download: [PowerPoint](hermes-browser-sidecar-en.pptx) · [PDF](hermes-browser-sidecar-en.pdf)

## Why a service in the middle

| Before | With this project |
| --- | --- |
| An extension tied to Hermes internals breaks on updates | It uses one documented /v1 protocol |
| Tokens stored in a browser extension can leak | Bearer tokens stay in the local service |
| Hermes can be reached in more than one way | Adapters translate for the browser bridge or the API server |

## What works today

<img src="images/features-en.png" alt="Side panel chat; Page context; Hybrid mode; Capability check">

## A question about the current page

<img src="images/flow-en.png" alt="Side panel → Sidecar → Adapter → Hermes → Side panel">

## What is in the repository

| Part | What it does |
| --- | --- |
| extension/ | Manifest V3 side panel for Chrome |
| protocol/ | Public request and response types |
| transports/ | Adapters: bridge.py and api_server.py |
| server.py, service.py | HTTP routes, adapter selection and error mapping |
| docs/ | Protocol, architecture, investigation and plan |

## Try it

1. Install the Python package and run hermes-browser-sidecar serve
2. Check /health and /v1/capabilities
3. Load the extension/ folder in Chrome and open a normal page

```bash
# clone this repository first
cd hermes-browser-sidecar
python3 -m pip install -e .

hermes-browser-sidecar serve
curl -sS http://127.0.0.1:8787/health

# Chrome: chrome://extensions > Load unpacked > extension/
```

## Current limits

- **No authentication.** Keep the service on 127.0.0.1; local authentication is planned for phase 4
- **No attachments or streaming.** Both are still on the TODO list
- **Not tested against a live Hermes.** The tests use fakes; the bridge response format comes from observation
- **Wide page access.** The extension asks for access to all sites in order to read page text

## Deck preview

[<img src="images/deck-en.png" alt="Deck preview">](hermes-browser-sidecar-en.pdf)
