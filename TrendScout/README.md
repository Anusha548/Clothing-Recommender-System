# TrendScout | Clothing recommendations

Anusha RD · Portfolio reconstruction

Explore 112 fictional garments across Indian and Western collections for women and men. This standalone reconstruction is separate from the [original repository](https://github.com/Anusha548/Clothing-Recommender-System). It uses generated illustrations, fictional stores and simulated prices in rupees. It contains no original shopper database.

## Try the demo

Open **../docs/index.html** from the repository or **TrendScout.html** after building in Chrome or Edge. The catalogue and matching logic work offline. Use Explore to open the Field Jacket, compare three prices and save it with the heart. Open For you to find similar items. Take the quiz to add your preferred collection, occasion and budget. Quiz answers affect ranking. Use the price filter for a strict ceiling.

Choose Search by photo and select a JPG, PNG or WebP file of up to 8 MB. A single centred garment on a plain contrasting background works best. Clear the photo to return to browsing. Photos are processed inside the tab. The wishlist and quiz use browser storage when available. Remove hearts and clear quiz preferences to reset them.

A T-shirt reference link opens an external retailer online. It does not establish a catalogue match, stock or current price. No checkout, live pricing or account system is provided.

## Run the local Django version

Use Python 3.12 on Linux or WSL. Extract the ZIP, open a terminal in the folder containing manage.py and run the following commands.

~~~bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python build.py
python manage.py check
python manage.py runserver 127.0.0.1:8000
~~~

Visit http://127.0.0.1:8000/ and leave the terminal open. Stop with Ctrl+C. Django serves the interface and a read-only JSON catalogue at /api/catalog/. The settings enable debugging for local development only.

The build regenerates TrendScout.html and replaces the demo table in trend-demo.sqlite3. Edit index.html and catalog.csv before rebuilding. Keep the 112 rows in their original sequence because each group of 16 maps to a four-by-four image sheet in static/. Use trusted catalogue content only.

## How recommendations work

- Similar pieces use scikit-learn TF-IDF and cosine similarity on product metadata, with category repeated three times to give it more weight.
- For you combines 60% quiz affinity with 40% average similarity to saved items. Saved items are excluded. These weights are design choices.
- Photo search compares mean foreground colour (65%) and outline occupancy (35%) using a small canvas sample. Background clutter, lighting, poses and low contrast can distort results. This is a visual heuristic without a trained image model.

## Checks

Run python evaluate.py to rebuild and check six manually chosen pairs in both directions. Ten of twelve targets ranked first and the other two ranked twelfth. These checks cover the initial 16 items as queries against the expanded catalogue. They do not measure shopper satisfaction or photo accuracy.

For browser tests, keep Django running and open a second terminal in the same folder.

~~~bash
source .venv/bin/activate
python -m pip install playwright
python -m playwright install chromium
python browser_check.py http://127.0.0.1:8000/
~~~

The test opens both versions, checks a catalogue screenshot as a photo query, applies quiz preferences, verifies wishlist persistence, compares prices and checks filters and narrow-screen layout. Set CHROMIUM_PATH to use an existing Chromium executable.
