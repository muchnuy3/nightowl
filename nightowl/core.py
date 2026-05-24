"""Core snippet management for NightOwl."""
from datetime import datetime
from typing import List, Dict, Optional


def create_snippet(title: str, code: str, language: str = "text") -> dict:
    """Create a new code snippet."""
    return {
        "title": title,
        "code": code,
        "language": language,
        "created_at": datetime.now().isoformat(),
        "starred": False,
        "tags": []
    }


def search_snippets(snippets: List[dict], query: str) -> List[dict]:
    """Search snippets by title, language, or content."""
    query_lower = query.lower()
    results = []
    for s in snippets:
        if (query_lower in s.get("title", "").lower() or
            query_lower in s.get("language", "").lower() or
            query_lower in s.get("code", "").lower()):
            results.append(s)
    return results


def highlight_syntax(code: str, language: str) -> str:
    """Apply basic syntax highlighting."""
    keywords = {
        "python": ["def", "class", "import", "from", "return", "if", "else", "elif",
                    "for", "while", "try", "except", "with", "as", "True", "False", "None"],
        "javascript": ["function", "const", "let", "var", "return", "if", "else",
                       "for", "while", "try", "catch", "true", "false", "null"],
        "rust": ["fn", "let", "mut", "pub", "struct", "enum", "impl", "trait",
                 "use", "mod", "match", "if", "else", "true", "false"],
    }
    kws = keywords.get(language, [])
    highlighted = code
    for kw in kws:
        highlighted = highlighted.replace(f" {kw} ", f' <span class="kw">{kw}</span> ')
    return highlighted
