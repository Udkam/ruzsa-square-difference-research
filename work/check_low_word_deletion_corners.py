"""Locate low-word deletions which change more than a single zero-width coordinate."""
import base64
import io
import re
import sys
import zipfile
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "research"))
from interval_moment_dual import cover_edges
from verify_interval_repacking import ARCHIVE_HASH, find_json, incoming
from hashlib import sha256


def load_data(q):
    source = (ROOT / "work/naslund-5a83f417.tex").read_text(encoding="utf-8")
    payload = re.search(r'PAYLOAD\s*=\s*"""(.*?)"""', source, re.DOTALL)
    raw = base64.b64decode("".join(payload.group(1).split()), validate=True)
    assert sha256(raw).hexdigest() == ARCHIVE_HASH
    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        return find_json(archive, f"/q{q}-")


def inspect(q, data):
    words, primes = data["points"], data["primes"]
    incoming_masks = incoming(words, primes, 1)
    edges, predecessors = cover_edges(incoming_masks)
    pred = [[] for _ in words]
    succ = [[] for _ in words]
    descendants = [0] * len(words)
    for u, v in edges:
        pred[v].append(u)
        succ[u].append(v)
    for v in reversed(range(len(words))):
        for u in succ[v]:
            descendants[v] |= (1 << u) | descendants[u]
    nonredundant = {}
    for v in range(len(words)):
        pairs = [(x, y) for x in pred[v] for y in succ[v]
                 if not (incoming_masks[y] >> x) & 1
                 and (descendants[x] & predecessors[y]) == (1 << v)]
        if pairs:
            nonredundant[v] = pairs
    print(q, len(words), "cover edges", len(edges), "critical intermediates", len(nonredundant),
          "corner counts", sorted(Counter(map(len,nonredundant.values())).items()))
    return nonredundant


if __name__ == "__main__":
    for modulus in map(int, sys.argv[1:] or ("437", "215")):
        inspect(modulus, load_data(modulus))
