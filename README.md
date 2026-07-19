# plex-to-letterboxd
App to sync users Plex account watch history with a Letterboxd account.

## Getting Started

### Prerequisites
- Python 3.11+
- Git

### Setup

Clone the repo, then run the setup script — it handles everything (Python version check, virtualenv creation, dependency install, and pre-commit hook installation):

**Windows (PowerShell)**
```powershell
git clone https://github.com/Ziziou91/plex-to-letterboxd.git
cd plex-to-letterboxd
.\scripts\setup.ps1
```

**macOS/Linux**
```bash
git clone https://github.com/Ziziou91/plex-to-letterboxd.git
cd plex-to-letterboxd
chmod +x scripts/setup.sh && ./scripts/setup.sh
```

After setup, activate the virtual environment for your shell session:

```powershell
# Windows
.\.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
```

### Pre-commit hooks

Pre-commit checks (lint, formatting, secret scanning) run automatically on every `git commit`. To bypass in an emergency:

```bash
git commit --no-verify -m "your message"
```

> ⚠️ Avoid bypassing — the hooks exist to prevent secrets and broken code reaching the repo.

### Verify your setup manually

```bash
ruff check services/
pre-commit run --all-files
```
