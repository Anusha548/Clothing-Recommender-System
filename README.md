# TrendScout · Clothing recommendation system

Explore 112 pieces of Indian and Western clothing, compare fictional store prices and find similar garments from a photo. This portfolio reconstruction by **Anusha RD** uses Python, scikit-learn, Django, SQLite and browser JavaScript.

**[Open live demo](https://anusha548.github.io/Clothing-Recommender-System/)** · [Download offline HTML](https://github.com/Anusha548/Clothing-Recommender-System/raw/refs/heads/main/docs/index.html) · [Source and setup](TrendScout/) · [Catalogue](TrendScout/catalog.csv)

![TrendScout collection with style quiz, photo search and clothing filters](docs/collection.png)

## Try it in a minute

Open the live demo above or save the linked HTML file as `TrendScout.html` and open it in Chrome or Edge. If you cloned the repository, open `docs/index.html` directly.

1. Open **Field Jacket** to compare three prices. Save it, then select **For you** to see how it influences the recommendations.
2. Take the style quiz to set a collection, occasion and preferred price. Use the price filter for a strict limit.
3. Search by photo with a single garment against a plain background. The browser processes the photo locally.

![Field Jacket price comparison and similar pieces](docs/comparison.png)

## How ranking works

| Feature | Method | Limitation |
| --- | --- | --- |
| Similar pieces | TF-IDF and cosine similarity over garment metadata | Depends on the catalogue tags |
| For you | 60% quiz affinity and 40% average similarity to saved items | Manually chosen weights |
| Photo search | 65% colour distance and 35% outline distance | Lighting and clutter can change the matches |

The catalogue uses generated images and simulated INR prices. The demo does not check live inventory or process purchases.

## Evaluation

[The ranking check](TrendScout/evaluate.py) looks for six hand-picked pairs in both directions across the 112-item catalogue. Ten targets ranked first. Wide Leg Trousers and Cargo Trousers ranked twelfth for each other. These examples come from the first 16 products and do not establish accuracy for new shoppers.

[Browser checks](TrendScout/browser_check.py) cover photo matching with a catalogue screenshot, the quiz, wishlist persistence, filters, price comparisons and a narrow viewport.

## Run the source

Follow the [Django setup and test guide](TrendScout/README.md). Run commands inside `TrendScout/`. The root-level database, management script and requirements belong to the original project and are separate from this reconstruction.

The self-contained GitHub Pages build lives in `docs/index.html`. To refresh it after changing the source, run `python build.py` inside `TrendScout/` and copy the generated `TrendScout.html` to `../docs/index.html`. The static demo runs without a Django server.
