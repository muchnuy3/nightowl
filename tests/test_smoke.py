"""Smoke tests for NightOwl project — 6 tests total."""
import importlib


def test_import_nightowl():
    mod = importlib.import_module("nightowl")
    assert hasattr(mod, "__version__")


def test_mock_agents():
    agent_names = ["snippet_collector","syntax_analyzer","tag_generator",
                   "search_engine","formatter","bookmark_sync","stats_dashboard"]
    for name in agent_names:
        mod = importlib.import_module(f"nightowl.agents.{name}")
        assert mod is not None


def test_server_app():
    from fastapi.testclient import TestClient
    from nightowl.server import app
    client = TestClient(app)
    resp = client.get("/")
    assert resp.status_code == 200
    assert "NightOwl" in resp.text


def test_cli_app():
    from nightowl.cli import app
    assert app is not None
    commands = [cmd.callback.__name__ for cmd in app.registered_commands if cmd.callback]
    assert "run" in commands


def test_pipeline():
    from nightowl.core import create_snippet
    result = create_snippet("test.py", "print('hello')", "python")
    assert isinstance(result, dict)
    assert "title" in result


def test_search():
    from nightowl.core import search_snippets
    snippets = [{"title": "hello", "lang": "python", "code": "print('hi')"}]
    results = search_snippets(snippets, "hello")
    assert len(results) >= 1
