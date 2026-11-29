# Data analysis

We use the product metadata of the Clothing, Shoes and Jewelry category of Amazon Reviews 2023 (Hou et al. [3]). All numbers in this section come from `data/sample.parquet` (249,762 rows, `make_sample.py` 2219c1e, seed 42), computed by `analysis/eda.py` and short pandas commands (our arithmetic); the pipeline figure, class counts, and the other descriptive charts are in Appendix B (B.2). Prices are missing for four of five listings, and the means of rating number (132.7) and price (\$44.80) sit far above their medians (12.0 and \$22.50), so both are heavy-tailed. The rating distribution is J-shaped, as Hu, Zhang, and Pavlou [5] describe for product reviews: 67.1% of products are rated at least 4.0, 14.1% exactly 5.0, and only 3.0% at most 2.0. Requiring at least 5 ratings for Task B removes 76,571 of the 249,762 products (30.7%) and leaves 138,355 of 199,838 training and 34,836 of 49,924 test products (histograms in Appendix B.2).

| Variable | n non-null | % missing | Mean | Median | SD |
|---|---|---|---|---|---|
| Price (USD) | 50,389 | 79.8 | 44.80 | 22.50 | 144.96 |
| Average rating (stars) | 249,762 | 0.0 | 4.08 | 4.20 | 0.75 |
| Rating number (count) | 249,762 | 0.0 | 132.7 | 12.0 | 794.1 |
| Cleaned-text words | 249,762 | 0.0 | 112.3 | 77.0 | 120.4 |
| Has a material label | 90,979 | 63.6 | n/a | n/a | n/a |

Table A. Descriptive statistics of the 249,762-row sample (`results/eda/descriptive_stats.csv`; the label row is from `results/eda/categorical_summary.csv`).

Let $p_{ik}$ be the percentage that listing $i$ states for known fiber $k$. The label is

$$y_i = \arg\max_{k}\, p_{ik},$$

with ties going to the fiber listed first in the string. Listings without a composition string get no label and are left out of Task A rather than guessed, and 90,979 of 249,762 (36.4%) receive one. `src/labels.py` merges the fibers into ten classes: cotton (33.0% of labeled listings), polyester (31.3%), leather (17.3%), nylon (5.9%), rayon (5.3%), other (3.8%), spandex (2.1%), wool (0.8%), rubber (0.3%), and metal (0.2%).

Model text joins the title, bullets, and description with every clause containing a percentage removed. The shared `strip_composition` in `src/labels.py` removes only strings of the form "90% Polyester", so it left a percentage sign in 13,373 of the 90,979 labeled listings (14.7%), and those leftovers leak the label: a first run on insufficiently cleaned text scored macro-F1 0.6397 (logistic regression) and 0.6932 (SVM), about 0.06 and 0.07 above the cleaned scores (our arithmetic from the two runs). `analysis/load_data.py` therefore blanks every clause that holds a digit followed by a percent sign, leaving 405 labeled listings with empty text, which we keep.

![Mean rating by dominant material (materials with at least 30 listings), from `python analysis/eda.py` on the 249,762-row sample.](../../results/eda/02_rating_by_material.png){width=33%}

Ratings are compressed near the top: the mean rating by material spans only 4.056 (spandex) to 4.226 (wool). An average of $n_i$ ratings has variance $\sigma^2 / n_i$, and products with at most 5 ratings (34.6% of the sample) have a rating standard deviation of 1.10, against 0.34 for the 26.7% with at least 50, so Task B keeps only products with at least 5 ratings and weights each training product by $s_i = \log(1 + n_i)$. Prices are not missing at random (unpriced products average 4.06 stars against 4.17 for priced ones), so the Task B features are log price, a has-price flag, title and text word counts, department, and the material label ("unknown" if unlabeled).

Task C replaces the star average with what buyers write about the fabric. The review file has 866,008 reviews of the sample products, and 154,677 of them (17.9%, our arithmetic) contain a sentence about the material. Each such sentence is scored by a small negation-aware lexicon as positive, negative, or neutral, and neutral sentences are dropped. For product $j$, let $P_j$ and $N_j$ be its numbers of positive and negative material sentences. The target is

$$s_j = \frac{P_j}{P_j + N_j}, \qquad P_j + N_j \ge 3,$$

and products with fewer than three polar sentences get no target (15,397 products qualify).
![Share of material sentences scored positive by the lexicon, by the star rating of the review (Task C, 866,008 reviews of the sample products; from `python analysis/review_sentiment.py`).](../../results/task_c_positive_by_stars.png){width=38%}

The figure shows why the target is worth building. Fabric praise rises steadily with the star rating, from 17.8% positive in 1-star reviews to 94.8% in 5-star reviews, so the lexicon behaves sensibly, yet the product-level correlation with the star average is only 0.292 (Spearman). Only 18.6% of 1-star reviews mention the material at all, and a 1-star review can be about something else, such as sizing (`results/review_sentiment_noise_examples.csv`), which fits the instructor's point that a star average mixes fabric opinion with shipping, size, and fit.
