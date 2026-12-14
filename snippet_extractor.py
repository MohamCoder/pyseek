import re


def extract_snippet(text, query_terms, max_len=110):
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    best_line = max(
        lines,
        key=lambda ln: len(set(re.findall(r"[a-z0-9]+", ln.lower())) & query_terms),
        default="",
    )
    snippet = best_line[:max_len]
    for term in query_terms:
        pattern = re.compile(rf"\b({re.escape(term)})\b", re.IGNORECASE)
        snippet = pattern.sub(r"\033[1;33m[\1]\033[0m", snippet)
    return snippet
