# NightOwl

**Dark-mode code snippet manager with syntax highlighting**

NightOwl is a sleek, dark-themed code snippet manager that helps you organize, search, and share your favorite code snippets with beautiful syntax highlighting.

## Features

- 🌙 Dark-mode UI with deep purple (#1a1a2e) theme
- ✨ Manual syntax highlighting for Python, JavaScript, and Rust
- 🔍 Real-time search by title, language, and content
- ⭐ Star/favorite snippets with sort by date or popularity
- 📋 Copy-to-clipboard for each snippet
- 🏷️ Language tags for easy categorization
- ➕ Add, edit, and delete snippets via web UI

## Quick Start

```bash
pip install -r requirements.txt
python -m nightowl serve
# Open http://localhost:8099
```

## CLI Commands

```bash
python -m nightowl hello --name "Developer"
python -m nightowl version
python -m nightowl serve --port 8099
```

## Running Tests

```bash
python -m pytest tests/ -q
```

## Project Structure

```
nightowl/
├── __init__.py
├── __main__.py
├── core.py
├── cli.py
├── server.py
├── agents/
│   ├── snippet_collector.py
│   ├── syntax_analyzer.py
│   ├── tag_generator.py
│   ├── search_engine.py
│   ├── formatter.py
│   ├── bookmark_sync.py
│   └── stats_dashboard.py
└── templates/
    └── sample_output.html
```

## License

MIT
