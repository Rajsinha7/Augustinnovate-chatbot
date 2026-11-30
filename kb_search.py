import json
import re
from pathlib import Path

_KB = json.loads((Path(__file__).parent / "knowledge_base.json").read_text(encoding="utf-8"))


def _normalize(text: str) -> str:
    return re.sub(r"[^a-z0-9\s']", " ", text.lower()).strip()


def get_reply(message: str) -> str:
    text = f" {_normalize(message)} "
    if not text.strip():
        return _KB["fallback"]

    best_score, best_answer = 0, None
    for article in _KB["articles"]:
        score = 0
        for kw in article["keywords"]:
            kw_norm = _normalize(kw)
            if f" {kw_norm} " in text:
                score += 2 + len(kw_norm.split())
        if score > best_score:
            best_score, best_answer = score, article["answer"]

    return best_answer if best_answer else _KB["fallback"]