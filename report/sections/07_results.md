# Results

All numbers are on the held-out test set of the ~250,000-product sample (249,762 rows, seed 42), scored through `src/evaluate.py`; intervals are 95% bootstrap intervals from the saved predictions (1,000 resamples, seed 42). Appendix B lists the command and result file behind each table, the Task B and C tables, and the confusion matrix.

| Task A model | Macro-F1 | Accuracy | 95% CI of macro-F1 |
|---|---|---|---|
| TF-IDF + logistic regression | 0.5799 | 0.7326 | 0.5648–0.5957 |
| TF-IDF + linear SVM | 0.6203 | 0.7872 | 0.6027–0.6359 |
| DistilBERT, unweighted (chosen on validation) | 0.6758 | 0.8075 | 0.6512–0.6968 |
| DistilBERT, class-weighted | 0.6576 | 0.7733 | 0.6365–0.6777 |

On the 18,318 test listings (10 classes), the SVM is higher than logistic regression on macro-F1 and accuracy and has the higher F1 on every one of the ten classes (checked against the saved predictions, our arithmetic); the paired interval of the macro-F1 gap is +0.029 to +0.052. The unweighted DistilBERT, chosen on validation before any test score existed, is 0.0555 above the SVM (paired interval 0.0325 to 0.0763) and 0.0960 above logistic regression (0.0729 to 0.1186). The class-weighted setting is 0.0182 below the unweighted model (paired interval −0.0343 to −0.0018), so class weights did not help here. The largest DistilBERT gains over the SVM are on spandex (+0.137) and metal (+0.297, on only 27 test listings; per-class table in Appendix B, differences our arithmetic). Cotton and polyester are confused with each other 1,221 times (6.7% of the test set, our arithmetic; confusion matrix in Appendix B).

On Task B, XGBoost has RMSE 0.4761 (interval 0.4715–0.4808) against 0.4955 for the weighted mean baseline, a gain of 3.9% (our arithmetic from the rounded table values; Table B.1), and the random forest is worse at 0.5044. The paired RMSE interval is −0.0208 to −0.0180 for XGBoost minus the baseline and +0.007 to +0.012 for the random forest, so both the gain and the shortfall exceed test-set sampling noise.

For Task C, DistilBERT fine-tuned on SST-2 agrees with the lexicon on 85.3% of the 146,981 polar sentences (Cohen's kappa 0.617), and across the 15,397 products with a target the Spearman correlation between the star average and material sentiment is 0.292 (Data analysis). On the same 3,093 test products (Table B.2), XGBoost did not beat the mean baseline on material sentiment (RMSE 0.7% worse, MAE 0.5% better): the paired intervals for XGBoost minus baseline, −0.0008 to +0.0045 in RMSE and −0.0036 to +0.0014 in MAE, both include zero, while on the same products it improves the star average by 4.4% in RMSE.

The working application is a Streamlit demo that loads the calibrated linear SVM and returns the top three materials with probabilities for a listing; the model scores macro-F1 0.643 and accuracy 0.7976 on the 18,318 test listings (`results/demo_model.csv`).

![Streamlit demo (calibrated linear SVM) on its built-in example, a Maxi skirt listing: rayon 91%, polyester 7%, cotton 1%. The app also notes that the listing's composition line says rayon.](../assets/demo_screenshot.png){width=35%}

Could we have done better? Probably, in three ways. First, DistilBERT had one seed per setting, a capped epoch search, and truncated inputs; each run needs a GPU (1,719.8 s for the two settings). Second, the linear models were scored once without tuning, on one fixed split instead of cross-validation. Third, Task C uses a lexicon, chosen for transparency and CPU speed, checked only against another model; hand-labeled material sentences would give a better target.
