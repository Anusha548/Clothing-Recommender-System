"""Hand-picked similarity checks, not a measurement of shopper satisfaction."""

from build import build
from statistics import mean

rows = build()
pairs = [(0, 8), (1, 9), (2, 14), (3, 15), (5, 13), (7, 11)]
tests = pairs + [(b, a) for a, b in pairs]
ranks = []
for i, j in tests:
    scores = rows[i]["scores"]
    ids = sorted(
        (k for k in range(len(rows)) if i != k and scores[k] > 0),
        key=lambda k: -scores[k],
    )
    rank = ids.index(j) + 1 if j in ids else None
    ranks.append(rank)
    print(rows[i]["name"], rows[j]["name"], rank)
print(
    "Hit@1",
    mean(r == 1 for r in ranks),
    "Hit@3",
    mean(bool(r and r <= 3) for r in ranks),
)
