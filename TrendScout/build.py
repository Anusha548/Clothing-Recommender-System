"""Use only the fictional catalogue. Run from this directory."""

import base64, csv, json, sqlite3
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def build():
    with open("catalog.csv", encoding="utf8") as file:
        rows = list(csv.DictReader(file))
    assert (
        len(rows) == 112
    ), "The product photo grid requires 112 rows in the original order."
    for i, row in enumerate(rows):
        row["id"] = i
        row["prices"] = [int(row.pop(k)) for k in ("studio", "market", "outlet")]
    vectors = TfidfVectorizer().fit_transform(
        [" ".join([r["category"]] * 3 + [r["color"], r["tags"],r["department"],r["style"],r["wear"]]) for r in rows]
    )
    scores = cosine_similarity(vectors)
    for row, score in zip(rows, scores):
        row["scores"] = score.round(8).tolist()
    with sqlite3.connect("trend-demo.sqlite3") as db:
        db.execute(
            "CREATE TABLE IF NOT EXISTS demo (id INTEGER PRIMARY KEY, item TEXT)"
        )
        db.execute("DELETE FROM demo")
        db.executemany(
            "INSERT INTO demo VALUES (?,?)", [(r["id"], json.dumps(r)) for r in rows]
        )
    html = Path("index.html").read_text(encoding="utf8")
    for image in Path("static").glob("*.jpg"):
        content = base64.b64encode(image.read_bytes()).decode()
        html = html.replace("/static/"+image.name, "data:image/jpeg;base64,"+content)
    html = html.replace(
        "await (await fetch('/api/catalog/')).json()",
        json.dumps(rows).replace("<", r"\u003c"),
    )
    Path("TrendScout.html").write_text(html, encoding="utf8")
    return rows


if __name__ == "__main__":
    build()
