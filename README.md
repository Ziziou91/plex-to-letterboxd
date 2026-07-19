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
# Windows (PowerShell)
.\.venv\Scripts\activate
# Windows (Git Bash)
source .venv/Scripts/activate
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

---

## Running Tests

Ensure your virtual environment is active first:
```bash
# Windows (PowerShell)
.venv\Scripts\activate
# Windows (Git Bash)
source .venv/Scripts/activate
# macOS/Linux
source .venv/bin/activate
```

### Unit tests
No external dependencies — run these locally at any time:

```bash
pytest services/app/tests/unit/ -v
```

### All tests
```bash
pytest services/ -v
```

### What's tested

| Module | Test file | Coverage |
|---|---|---|
| `plex_formatter.py` | `tests/unit/test_plex_formatter.py` | `format_watch_history`, `_extract_year` — normal, empty, and edge case XML responses |

---

## Project Structure

```
plex-to-letterboxd/
├── .pre-commit-config.yaml   # lint, format, secret scanning on commit
├── .gitignore
├── pyproject.toml            # ruff lint/format config
├── requirements-dev.txt      # dev dependencies (ruff, pytest, pre-commit)
├── scripts/
│   ├── setup.ps1             # Windows setup
│   └── setup.sh              # macOS/Linux setup
├── docs/
│   └── technical-decisions.md
└── services/
    └── app/
        ├── main.py           # entrypoint — config loading, wires modules together
        ├── plex_client.py    # Plex API HTTP calls
        ├── plex_formatter.py # transforms API response → formatted output
        ├── requirements.txt  # app runtime dependencies (goes in Docker image)
        └── tests/
            └── unit/
                ├── fixtures/ # static XML fixtures for unit tests
                └── test_plex_formatter.py
```
