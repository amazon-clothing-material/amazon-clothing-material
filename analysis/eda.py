"""Exploratory data analysis for the Amazon clothing-material project.

Owner: Nguyen Ha (Issue #1, Week 1).

Run from the repo root:

    python analysis/eda.py

Reads `data/sample.parquet` when it exists (built by `src/make_sample.py`,
Rui Song). Until then it falls back to the first 10,000 metadata records in
`data/meta_head.jsonl` and labels them with the shared rule in
`explore_sample.dominant()` — percentage composition strings only, exactly
as AGENTS.md specifies.

Outputs descriptive_stats.csv and categorical_summary.csv (D0) and eleven
Plotly charts (interactive HTML + static PNG) in `results/eda/`: 01-06 as before,
07-11 = D1 rating histogram, D2 rating_number (log), D3 text length by material,
D4 labeled share by department, D5 Task C sentiment (needs the local
data/reviews_sample.parquet). Prints the numbers each chart shows.
"""

# %% Imports and config
from pathlib import Path

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
OUT_DIR = ROOT / "results" / "eda"
SEED = 42

# %% Load the data (sample.parquet preferred, meta_head.jsonl fallback)

from load_data import load_data

df, DATA_VERSION = load_data()
print(f"Data: {DATA_VERSION}; seed={SEED}")

# %% Derived columns used by several charts

df = (df
      .assign(has_price=lambda d: d.price.notna(),
              log_price=lambda d: np.log10(d.price.where(d.price > 0)),
              price_band=lambda d: pd.cut(
                  d.price, bins=[0, 10, 25, 50, 100, 250, np.inf],
                  labels=["<$10", "$10–25", "$25–50", "$50–100", "$100–250", ">$250"])))

labeled = df.dropna(subset=["material"])

# %% Chart 1: how many listings carry each dominant material

material_counts = (labeled
                   .groupby("material", as_index=False)
                   .size()
                   .rename(columns={"size": "listings"})
                   .sort_values("listings", ascending=True))

fig1 = px.bar(material_counts, x="listings", y="material", orientation="h",
              title="Listings by dominant material (percentage-labeled rows only)",
              labels={"listings": "Listings", "material": "Dominant material"})
fig1.update_layout(template="plotly_white")

# %% Chart 2: average rating by dominant material

rating_by_material = (labeled
                      .groupby("material")
                      .agg(mean_rating=("average_rating", "mean"),
                           listings=("average_rating", "size"))
                      .reset_index()
                      .query("listings >= 30")
                      .sort_values("mean_rating"))

fig2 = px.bar(rating_by_material, x="mean_rating", y="material", orientation="h",
              text="listings",
              title="Average rating by dominant material (materials with ≥30 listings)",
              labels={"mean_rating": "Mean average rating", "material": "Dominant material",
                      "listings": "Listings"})
fig2.update_layout(template="plotly_white", xaxis_range=[3.4, 4.8])
fig2.update_traces(textposition="outside")

# %% Chart 3: average rating by department

rating_by_dept = (df
                  .groupby("department")
                  .agg(mean_rating=("average_rating", "mean"),
                       listings=("average_rating", "size"))
                  .reset_index()
                  .query("listings >= 100")
                  .sort_values("mean_rating"))

fig3 = px.bar(rating_by_dept, x="mean_rating", y="department", orientation="h",
              text="listings",
              title="Average rating by department (departments with ≥100 listings)",
              labels={"mean_rating": "Mean average rating", "department": "Department",
                      "listings": "Listings"})
fig3.update_layout(template="plotly_white", xaxis_range=[3.4, 4.8])
fig3.update_traces(textposition="outside")

# %% Chart 4: price distribution (log scale)

priced = df.dropna(subset=["log_price"])
fig4 = px.histogram(priced, x="log_price", nbins=40,
                    title="Price distribution (log10 of price, priced listings only)",
                    labels={"log_price": "log10(price in USD)"})
fig4.update_layout(template="plotly_white", yaxis_title="Listings")

# %% Chart 5: average rating by price band

rating_by_band = (df
                  .dropna(subset=["price_band"])
                  .groupby("price_band", observed=True)
                  .agg(mean_rating=("average_rating", "mean"),
                       listings=("average_rating", "size"))
                  .reset_index())

fig5 = px.bar(rating_by_band, x="price_band", y="mean_rating", text="listings",
              title="Average rating by price band",
              labels={"mean_rating": "Mean average rating", "price_band": "Price band",
                      "listings": "Listings"})
fig5.update_layout(template="plotly_white", yaxis_range=[3.8, 4.6])
fig5.update_traces(textposition="outside")

# %% Chart 6: missing prices — where they are, and whether they rate differently

missing_by_dept = (df
                   .groupby("department")
                   .agg(missing_share=("has_price", lambda s: 1 - s.mean()),
                        listings=("has_price", "size"))
                   .reset_index()
                   .query("listings >= 100")
                   .sort_values("missing_share", ascending=True))

rating_by_price_known = (df
                         .groupby("has_price")
                         .agg(mean_rating=("average_rating", "mean"),
                              listings=("average_rating", "size"))
                         .reset_index()
                         .assign(group=lambda d: np.where(d.has_price, "Price listed", "Price missing")))

fig6 = make_subplots(rows=1, cols=2,
                     subplot_titles=("Share of listings with no price, by department",
                                     "Mean rating: price listed vs missing"))
fig6.add_trace(go.Bar(x=missing_by_dept.missing_share, y=missing_by_dept.department,
                      orientation="h", showlegend=False), row=1, col=1)
fig6.add_trace(go.Bar(x=rating_by_price_known.group, y=rating_by_price_known.mean_rating,
                      text=rating_by_price_known.listings, textposition="outside",
                      showlegend=False), row=1, col=2)
fig6.update_layout(template="plotly_white", title_text="Missing-price analysis")
fig6.update_xaxes(title_text="Share with no price", row=1, col=1)
fig6.update_yaxes(title_text="Mean average rating", range=[3.8, 4.6], row=1, col=2)

# %% D0: descriptive statistics (printed and saved before any chart or model)
# average_rating and rating_number are described here, never used as features.

OUT_DIR.mkdir(parents=True, exist_ok=True)
words = lambda s: s.fillna("").str.split().str.len()  # noqa: E731
df = df.assign(title_words=lambda d: words(d.title), text_words=lambda d: words(d.text))
labeled = df.dropna(subset=["material"])

STAT_COLS = {"price": "price (USD)", "average_rating": "average_rating (stars)",
             "rating_number": "rating_number (count)", "title_words": "title word count",
             "text_words": "cleaned-text word count"}
desc = (df[list(STAT_COLS)].describe().T
        .rename(columns={"count": "n_non_null", "std": "sd", "25%": "p25", "50%": "median", "75%": "p75"})
        .assign(pct_missing=lambda t: 100 * (1 - t.n_non_null / len(df)))
        .loc[:, ["n_non_null", "pct_missing", "mean", "sd", "min", "p25", "median", "p75", "max"]]
        .round(3).rename(index=STAT_COLS))
desc.to_csv(OUT_DIR / "descriptive_stats.csv", index_label="variable")
print(f"\nD0 descriptive statistics ({len(df):,} rows; text is the cleaned model input):")
print(desc.to_string())
print(f"empty cleaned text: {(df.text_words == 0).sum():,} rows overall, "
      f"{(labeled.text_words == 0).sum():,} labeled")

def cat_rows(table, counts, denominator=None):
    denominator = denominator or counts.sum()
    return [{"table": table, "category": k, "n": int(v), "share": round(v / denominator, 4),
             "denominator": int(denominator)} for k, v in counts.items()]

split_n = df.groupby("split").size()
split_labeled = labeled.groupby("split").size()
dept = df.department.fillna("Unknown").str.lower()  # "Womens"/"womens" are one department here
cat = (cat_rows("department (all rows, lower-cased)", dept.value_counts())
       + cat_rows("labeled overall", df.material.notna().map({True: "labeled", False: "unlabeled"}).value_counts())
       + [r for s in ("train", "test") for r in cat_rows(f"labeled share in {s} split", pd.Series({"labeled": split_labeled[s]}), split_n[s])]
       + [r for s in ("train", "test")
          for r in cat_rows(f"material class, {s} split (labeled rows)", labeled.query("split == @s").material.value_counts())])
cat = pd.DataFrame(cat)
cat.to_csv(OUT_DIR / "categorical_summary.csv", index=False)
print("\nD0 categorical summary (top 12 departments shown; all rows are in the csv):")
print(pd.concat([cat[cat.table.str.startswith("department")].head(12), cat[~cat.table.str.startswith("department")]]).to_string(index=False))

# %% Chart style for D1-D5: sized for 40-45% of a letter page and for a 16:9 slide

BLUE = "#636EFA"  # plotly default blue, as in charts 1-6
GREY = "#8C8C8C"
ORANGE = "#E69F00"  # Okabe-Ito, colorblind-safe


def finish(fig, title, xtitle=None, ytitle=None):
    fig.update_layout(template="plotly_white", title=dict(text=title, font_size=22, x=0.01),
                      font_size=18, margin=dict(t=120, l=70, r=30, b=70), showlegend=False)
    if xtitle:
        fig.update_xaxes(title_text=xtitle)
    if ytitle:
        fig.update_yaxes(title_text=ytitle)
    return fig


# %% D1: average_rating histogram (the J-shape)

ar = df.average_rating.dropna()
share = lambda m: 100 * m.mean()  # noqa: E731
print(f"\nD1 average_rating (n={len(ar):,}): mean {ar.mean():.2f}, median {ar.median():.2f}; "
      f"{share(ar >= 4.0):.1f}% >= 4.0, {share(ar >= 4.5):.1f}% >= 4.5, {share(ar == 5.0):.1f}% exactly 5.0, "
      f"{share(ar <= 2.0):.1f}% <= 2.0")
fig_d1 = go.Figure(go.Histogram(x=ar, xbins=dict(start=1, end=5.05, size=0.1), marker_color=BLUE))
finish(fig_d1, f"Most products are rated 4 stars or higher ({share(ar >= 4.0):.0f}%),<br>with a spike at 5.0",
       "Average star rating of the product (stars)", "Products")

# %% D2: rating_number on a log axis, with the Task B >= 5 filter

MIN_RN = 5  # same filter as analysis/rating.py
rn = df.rating_number.dropna()
edges = np.unique(np.round(np.logspace(0, np.log10(rn.max() + 1), 40)))
counts, _ = np.histogram(rn, bins=edges)
mid = np.sqrt(edges[:-1] * edges[1:])
b = df.dropna(subset=["average_rating"])
b_kept = b.query("rating_number >= @MIN_RN")
print(f"\nD2 rating_number (n={len(rn):,} non-null, {len(df) - len(rn):,} missing): median {rn.median():.0f}, "
      f"max {rn.max():,.0f}; filter >= {MIN_RN} drops {(rn < MIN_RN).sum():,} products ({share(rn < MIN_RN):.1f}%)")
bn, kn = b.split.value_counts(), b_kept.split.value_counts()
print(f"Task B rows (average_rating present, rating_number >= {MIN_RN}): "
      f"train {bn['train']:,} -> {kn['train']:,}, test {bn['test']:,} -> {kn['test']:,}")
fig_d2 = go.Figure([go.Bar(x=mid, y=counts, marker_color=BLUE),
                    go.Scatter(x=[MIN_RN, MIN_RN], y=[0, counts.max()], mode="lines+text", line=dict(color=ORANGE, width=3),
                               text=["", f"Task B keeps ≥{MIN_RN} →"], textposition="top right", textfont_color=ORANGE)])
finish(fig_d2, f"{share(rn < MIN_RN):.0f}% of products have fewer than {MIN_RN} ratings<br>and are dropped from Task B",
       "Number of ratings behind the average (log scale)", "Products")
fig_d2.update_xaxes(type="log")

# %% D3: cleaned-text word count by material (the Task A input)

order = labeled.groupby("material").text_words.median().sort_values(ascending=False).index
cap = labeled.text_words.quantile(0.99)
q = labeled.groupby("material").text_words.describe()[["count", "25%", "50%", "75%"]].loc[order].round(0)
print(f"\nD3 cleaned-text word count by material (labeled rows, n={len(labeled):,}; chart axis clipped at p99 = {cap:.0f}):")
print(q.to_string())
fig_d3 = go.Figure([go.Box(y=labeled.text_words[labeled.material == m], name=m, marker_color=BLUE, boxpoints=False) for m in order])
med = labeled.groupby("material").text_words.median().sort_values()
print(f"overall labeled median {labeled.text_words.median():.1f} words; class medians {med.iloc[0]:.1f} ({med.index[0]}) "
      f"to {med.iloc[-1]:.1f} ({', '.join(med.index[med == med.iloc[-1]])})")
finish(fig_d3, f"Median text length runs from {med.iloc[0]:.0f} words ({med.index[0]})<br>"
       f"to {med.iloc[-1]:.0f} ({' and '.join(med.index[med == med.iloc[-1]])}) across materials",
       "Dominant material", "Words in cleaned listing text")
fig_d3.update_yaxes(range=[0, cap])
fig_d3.add_annotation(text=f"Axis clipped at the 99th percentile ({cap:.0f} words)", xref="paper", yref="paper",
                      x=1, y=1, showarrow=False, xanchor="right", yanchor="bottom", font_size=14)
fig_d3.update_layout(margin=dict(l=90))

# %% D4: labeled share by department (coverage / selection bias)

cov = (df.assign(labeled=df.material.notna(), department=dept)
       .groupby("department").agg(share=("labeled", "mean"), listings=("labeled", "size"))
       .query("listings >= 1000").sort_values("share"))
overall = df.material.notna().mean()
print(f"\nD4 labeled share by department (listings >= 1,000), overall {100 * overall:.1f}%:")
print((100 * cov.share).round(1).rename("labeled %").to_frame().join(cov.listings).to_string())
ylab = [f"{d} (n={n:,})" for d, n in zip(cov.index, cov.listings)]
fig_d4 = go.Figure(go.Bar(x=100 * cov.share, y=ylab, orientation="h", marker_color=BLUE))
fig_d4.add_trace(go.Scatter(x=[100 * overall] * 2, y=[ylab[0], ylab[-1]], mode="lines",
                            line=dict(color=ORANGE, width=3, dash="dash")))
finish(fig_d4, f"Only {100 * overall:.0f}% of listings (orange line) state a material<br>percentage; coverage varies by department",
       "Listings with a labeled material (% of department)", "Department (n = listings)")
fig_d4.update_layout(margin=dict(l=260))

# %% D5: Task C material-sentiment score and polar sentences per product
# Reuses the lexicon and polarity() of analysis/review_sentiment.py: that file runs the whole
# model at import, so only its part above "Load the sample" is executed here. The reviews come
# from the local cache data/reviews_sample.parquet it wrote (no re-stream of the 7 GB file).

REVIEWS_CACHE = DATA_DIR / "reviews_sample.parquet"
charts = {"01_material_counts": fig1, "02_rating_by_material": fig2,
          "03_rating_by_department": fig3, "04_price_distribution": fig4,
          "05_rating_by_price_band": fig5, "06_missing_price": fig6,
          "07_rating_histogram": fig_d1, "08_rating_number_log": fig_d2,
          "09_text_words_by_material": fig_d3, "10_labeled_share_by_department": fig_d4}
if REVIEWS_CACHE.exists():
    rs_path = ROOT / "analysis" / "review_sentiment.py"
    lex = {"__file__": str(rs_path), "__name__": "review_sentiment_lexicon"}
    exec(compile(rs_path.read_text(encoding="utf-8").split("# %% Load the sample")[0], str(rs_path), "exec"), lex)
    rev = pd.read_parquet(REVIEWS_CACHE).reset_index(names="review_id")
    sent = (rev.assign(sentence=lambda d: (d.title + ". " + d.text).str.split(lex["SENTENCE_SPLIT"], regex=True))
            .explode("sentence").assign(sentence=lambda d: d.sentence.fillna("").map(lex["normalize"]))
            .loc[lambda d: d.sentence.str.contains(lex["MATERIAL_WORD"])]
            .assign(polarity=lambda d: d.sentence.map(lex["polarity"])).query("polarity != 0"))
    per = sent.groupby("parent_asin").polarity.agg(polar="size", sentiment=lambda p: (p > 0).mean())
    MIN_POLAR = lex["MIN_POLAR"]
    kept = per.query("polar >= @MIN_POLAR")
    n_prod = rev.parent_asin.nunique()
    print(f"\nD5 Task C: {len(rev):,} reviews of {n_prod:,} products (<= {lex['MAX_REVIEWS']} each); "
          f"{len(per):,} products have >= 1 polar material sentence, {len(kept):,} have >= {MIN_POLAR} (Task C targets; "
          f"review_sentiment.csv has 12,304 train + 3,093 test = 15,397)")
    print(f"polar sentences per product: median {per.polar.median():.0f}, mean {per.polar.mean():.1f}, "
          f"{share(per.polar < MIN_POLAR):.1f}% of products with >=1 have < {MIN_POLAR}")
    print(f"material_sentiment (targets): mean {kept.sentiment.mean():.3f}, median {kept.sentiment.median():.3f}, "
          f"sd {kept.sentiment.std():.3f}; {share(kept.sentiment == 1):.1f}% are exactly 1.0, {share(kept.sentiment <= 0.5):.1f}% <= 0.5")
    fig_d5 = make_subplots(rows=1, cols=2, horizontal_spacing=0.12,
                           subplot_titles=("Material-sentiment score", "Polar material sentences"))
    fig_d5.add_trace(go.Histogram(x=kept.sentiment, xbins=dict(start=0, end=1.0001, size=0.05), marker_color=BLUE), row=1, col=1)
    fig_d5.add_trace(go.Histogram(x=per.polar.clip(upper=30), xbins=dict(start=0.5, end=30.5, size=1), marker_color=BLUE), row=1, col=2)
    fig_d5.add_trace(go.Scatter(x=[MIN_POLAR - 0.5] * 2, y=[0, int(per.polar.clip(upper=30).value_counts().max())], mode="lines", line=dict(color=ORANGE, width=3, dash="dash")), row=1, col=2)
    finish(fig_d5, f"Reviewers mostly praise the material: median score {kept.sentiment.median():.2f}<br>"
           f"({len(kept):,} products with ≥{MIN_POLAR} polar sentences)")
    fig_d5.update_xaxes(title_text="Positive share (0-1)", row=1, col=1)
    fig_d5.update_xaxes(title_text="Sentences per product (30 = 30+)", row=1, col=2)
    fig_d5.layout.annotations[1].text = f"Polar sentences (orange: ≥{MIN_POLAR} kept)"
    fig_d5.update_yaxes(title_text="Products", row=1, col=1)
    fig_d5.update_annotations(font_size=18)
    charts["11_task_c_sentiment"] = fig_d5
else:
    print("\nD5 skipped: data/reviews_sample.parquet missing (run analysis/review_sentiment.py once to build it)")

# %% Save every chart as HTML + PNG and print the headline numbers

for name, fig in charts.items():
    fig.write_html(OUT_DIR / f"{name}.html", include_plotlyjs="cdn")
    if name[:2] in {"01", "02", "03", "04", "05", "06"}:  # unchanged size for the original six
        fig.write_image(OUT_DIR / f"{name}.png", width=1100, height=650, scale=1.5)
    else:
        fig.write_image(OUT_DIR / f"{name}.png", width=900, height=560, scale=2)
    print(f"saved results/eda/{name}.html/.png")

summary = {
    "rows": len(df),
    "labeled_share": round(float(df.material.notna().mean()), 4),
    "missing_price_share": round(float(1 - df.has_price.mean()), 4),
    "mean_rating": round(float(df.average_rating.mean()), 3),
    "top_material": material_counts.iloc[-1].material,
    "departments": int(df.department.nunique()),
    "data_version": DATA_VERSION,
    "seed": SEED,
    "command": "python analysis/eda.py",
}
print(summary)
