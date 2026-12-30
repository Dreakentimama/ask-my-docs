"""Find the passages in your files that best match a question. No AI, always cited."""
import math
import re
from collections import Counter
from pathlib import Path

STOPWORDS = set("a an the is are was be of in on at to and or do does how what when where i my can you".split())

def words(text):
    return [w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOPWORDS]

def load(folder):
    """One passage per non-empty line, with its file and line number."""
    return [{"file": path.name, "line": n, "text": line.strip()}
            for path in sorted(Path(folder).glob("*.md"))
            for n, line in enumerate(path.read_text().splitlines(), 1)
            if line.strip() and not line.startswith("#")]

def search(question, passages, top=3):
    """Rank by shared words, counting rare words for more. Empty list means not found."""
    bags = [Counter(words(p["text"])) for p in passages]
    results = []
    for passage, bag in zip(passages, bags):
        score = sum(math.log(1 + len(bags) / sum(w in b for b in bags))
                    for w in set(words(question)) if w in bag)
        if score:
            results.append({**passage, "score": round(score, 2)})
    return sorted(results, key=lambda r: -r["score"])[:top]
