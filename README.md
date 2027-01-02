⚠️ Not ready for use, stopped development ⚠️

<div align="center">

> **AI Hub for Linux**
>
> **All your AI assistants. One Linux app. Privacy-first.**
>
> [![License: GPL-3.0](https://img.shields.io/badge/License-GPL%203.0-blue.svg)](https://opensource.org/licenses/GPL%203.0)
> [![Version](https://img.shields.io/badge/Version-0.1.0--beta-green.svg)](https://github.com/Daskashk/aihub-desktop/releases)
> [![Platform](https://img.shields.io/badge/Platform-Linux-fcc624.svg?logo=linux&logoColor=black)](https://github.com/Daskashk/aihub-desktop)

A lightweight, privacy-focused native Linux desktop application that brings **65+ AI assistants** together in a single tabbed interface. Built with **Python/Qt6/QtWebEngine** — native performance with Chromium-powered web rendering.

**Desktop port of the acclaimed [AI Hub for Android](https://github.com/SilentCoderHere/aihub)** by [SilentCoder](https://github.com/SilentCoderHere).

</div>

## ✨ Features

### Unified AI Workspace
Access **65+ AI assistants** — from ChatGPT and Claude to Gemini and DeepSeek — all within a single native window. Each service runs in its own isolated WebEngine tab with persistent login sessions. Open up to 9 services simultaneously and switch between them instantly.

### Favorites & Service Ordering
Mark your most-used services as favorites — they appear at the top of the sidebar. Reorder enabled services with ▲/▼ buttons in the Services settings tab; changes reflect live without restarting.

### Network Privacy Firewall
All requests are intercepted at the WebEngine policy level. Only whitelisted domains for each AI service are allowed through. Trackers, ads, and telemetry domains are blocked before they load.

### Remotely Updated Service Directory
The AI service catalog and domain filtering rules are fetched from a shared [remote configuration repository](https://github.com/SilentCoderHere/aihub-config-data). New services and updated rules are delivered without requiring an app update.

### Privacy & Pricing Badges
Every service is labelled with **Privacy** (Focused / Friendly / Not for Privacy) and **Pricing** (Free / Freemium / Paid) badges for informed decisions at a glance.

### Custom JavaScript & CSS Injection
Inject custom JS and/or CSS into every service page after load — for styling fixes, accessibility, or any client-side modification.

### Proxy Support
Route all service traffic through an HTTP or SOCKS5 proxy. Settings live in their own Network tab.

### External Link Handling
Optionally open external links (domains outside a service's allowlist) in your system browser instead of within the WebView.

### Zoom Controls
Fine-grained zoom (15% steps) with a visible percentage indicator. Reset to 100% with one click.

### Storage Management
Clear page cache or all data with confirmation dialogs. Cache clearing only removes temporary files; full data clear removes cookies, local storage, and cached remote data.

---

## 🛡️ Privacy & Security

| Layer | Protection |
|-------|-----------|
| **Network Firewall** | All requests intercepted via policy. Only whitelisted domains per service pass through. |
| **Domain Blocking** | Tracking/ad domains blocked at the policy level. Configurable on/off toggle. |
| **External Link Guard** | Links to unknown domains can be routed to the system browser, never loaded inside the app. |
| **URL Validation** | Validates `http:` / `https:` protocols before delegating to system browser. |
| **Session Isolation** | Each service WebEngine is independent — no cross-service cookie leakage. |
| **Custom Code Escaping** | CSS injection escapes backticks and `${}` to prevent template injection in the eval context. |

---

## 🤖 Supported AI Services

AI Hub for Linux currently supports **65+ AI assistants** across multiple categories. The full list is dynamically loaded from the [config repository](https://github.com/SilentCoderHere/aihub-config-data).

### Popular
ChatGPT, Claude, Gemini, DeepSeek, Grok, Copilot, Perplexity, Meta AI

### Privacy-Focused
Duck AI, Venice, Lumo (Proton), Brave, OpenRouter Chat, TurboSeek, Euria (Infomaniak)

### Research & Academic
Consensus, Elicit, SciSpace AI, Paperguide AI, Google NotebookLM

### Regional & Multilingual
Qwen, Kimi, Doubao, Ernie, Zhipu Qingyan, Xunfei Starfire, Tencent Yuanbao, PLLuM, Indus, SEA-LION

...and many more. Complete list at [ai_services_list.json](https://raw.githubusercontent.com/SilentCoderHere/aihub-config-data/main/ai_services_list.json).

---

## 📥 Installation

### Requirements
- **Linux** (tested on Ubuntu 20.04+, Debian 12+, Fedora 35+)
- **Python 3.10+**
- **PyQt6** with QtWebEngine support
- **Qt6 WebEngine** libraries (usually included with PyQt6)

### Install dependencies

On Debian/Ubuntu:
```bash
sudo apt install python3-pyqt6 python3-pyqtwebengine
```

Or using pip:
```bash
pip install PyQt6 PyQtWebEngine
```

### Run from source
```bash
git clone https://github.com/yourusername/aihub-desktop.git
cd aihub-desktop
python3 app.py
```

### Build standalone AppImage
*(Coming soon — workflow configured)*

---

## ⚙️ Configuration

Settings are accessible through the in-app Settings dialog (gear icon in the toolbar):

| Setting | Default | Description |
|---------|---------|-------------|
| Load Last Opened AI | Enabled | Reopen last used service on startup |
| Default AI Assistant | chatgpt | Default service fallback |
| Font Size | 16 | Global text size in web pages |
| Enable Zoom | True | Show zoom controls |
| Third-Party Cookies | Enabled | Allow cross-origin cookies |
| Block Ads & Trackers | Enabled | Toggle the network-level blocker |
| Open External Links | Disabled | Route off-domain links to system browser |
| Update Frequency | Every 3 days | Auto-check interval for remote data |
| Desktop View Mode | False | Render pages as desktop vs mobile |
| Proxy | Disabled | Route traffic through proxy server |

### Proxy (Network tab)
| Setting | Default | Description |
|---------|---------|-------------|
| Enable Proxy | Disabled | Toggle routing through proxy |
| Type | HTTP | HTTP or SOCKS5 |
| Host/Port | — | Proxy server address |

### Config file
```
~/.config/aihub-desktop/config.json
```

### Data cache
```
~/.config/aihub-desktop/data/remote_services.json
~/.config/aihub-desktop/data/remote_rules.json
~/.cache/aihub-desktop/
```

---

## 🏗️ Architecture

```
aihub-desktop/
├── app.py                  # Single-file Qt6/QtWebEngine application
│   ├── Gtk.Application     # App lifecycle & window management
│   ├── Gtk.Paned           # Sidebar | WebView stack layout
│   ├── QWebEngineView      # Per‑service web engine (full features)
│   ├── QTabWidget          # Tabbed browsing interface
│   ├── Gtk.Notebook        # Settings dialog (General/Network/Services/Injection/About)
│   ├── config persistence  # JSON at ~/.config/aihub-desktop/config.json
│   ├── remote data fetch   # Background thread pulls services + rules
│   ├── domain blocking     # decide-policy interception
│   ├── proxy support       # Environment‑variable based
│   └── custom injection    # JS/CSS on load‑finished
```

Python with native Qt6 widgets. The WebEngine handles all web page rendering, JavaScript execution, and CSS styling — providing full feature parity with the Android WebView.

---

## ⌨️ Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| ← / → | Back / Forward (in current tab) |
| F5 | Reload current page |
| Esc | Stop loading |
| ⋮ | Open Settings |
| Ctrl+L | Focus address bar |

---

## 🤝 Contributing

Contributions welcome! This project is **Linux-first** by design — please keep ports focused on Linux platforms.

- **Code** — Fix bugs, add features, improve Qt6 styling
- **Testing** — Report issues, test on different distros
- **AI Service Data** — Suggest services or update domain rules at [config-data repo](https://github.com/SilentCoderHere/aihub-config-data)
- **Documentation** — Improve this README, write guides

---

## 🙏 Credits & Acknowledgements

- **[AI Hub for Android](https://github.com/SilentCoderHere/aihub)** by [Silent Coder](https://github.com/SilentCoderHere) — the original Android app this Linux port is based on
- **[aihub-config-data](https://github.com/SilentCoderHere/aihub-config-data)** — shared remote configuration for services and domain rules
- **Qt6** — for native desktop rendering and WebEngine
- **PyQt6** — Python bindings for Qt6
- Community: [#aihub-silentcoder:matrix.org](https://matrix.to/#/#aihub-silentcoder:matrix.org) · [#topic-guild:matrix.org](https://matrix.to/#/#topic-guild:matrix.org) · [@topicguild](https://t.me/topicsguild)

---

## 📜 License

GNU General Public License v3.0. See [LICENSE](LICENSE) for details.

---

**[⬆ Back to Top](#ai-hub-desktop)**

Linux-only · Made with Python/Qt6 · Made with AI assistant · Based on [AI Hub for Android](https://github.com/SilentCoderHere/aihub)
