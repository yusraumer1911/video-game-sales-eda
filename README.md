# Video Game Sales — EDA & Dashboard

An exploratory data analysis of the **Video Game Sales** dataset (Kaggle, by Gregory Smith; scraped from VGChartz), with an interactive Streamlit dashboard.

**Live dashboard:** <!-- LIVE_APP_LINK --> *(link added after Streamlit deployment)*

## Dataset

- File: `vgsales.csv` — 16,598 games × 11 columns (16,327 rows after cleaning)
- One row = one game on one platform, with sales in millions for North America, Europe, Japan, other regions and worldwide (1980–2020)
- Cleaning: Publisher missing values filled with "Unknown" (58), rows with unknown Year dropped (271), Year converted to integer, 0 duplicate rows, sales outliers kept (they are real best-sellers)

## Key findings

1. **A few hits dominate** — half of all games sell 0.17M or less, while Wii Sports alone sold 82.74M.
2. **North America decides global success** — NA sales correlate 0.94 with global sales; Japan is the most different market (0.61) and is the only region where Role-Playing games beat their North America average.
3. **Platform games earn the most per game (0.95M average)** even though Action releases the most games; the PS2 is the top platform overall (1,233.5M) and Nintendo the top publisher (1,784.4M).

## Files

- `analysis.ipynb` — full EDA notebook (Steps 1–7, with explanations under every output)
- `app.py` — Streamlit dashboard (3 filters, 4 key numbers, 6 Plotly graphs, raw-data view, findings)
- `vgsales.csv` — the dataset
- `images/` — graphs exported from the notebook for the presentation slides
- `requirements.txt` — Python dependencies

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```
