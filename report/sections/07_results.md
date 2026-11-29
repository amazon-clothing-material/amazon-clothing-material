# Results

All numbers are on the held-out test set of the ~250,000-product sample (249,762 rows, seed 42), scored through `src/evaluate.py`; intervals are 95% bootstrap intervals from the saved predictions (1,000 resamples, seed 42). Appendix B lists the command behind each table, the Task B and C tables, and the confusion matrix.

| Task A model | Macro-F1 | Accuracy | 95% CI of macro-F1 |
|---|---|---|---|
| TF-IDF + logistic regression | 0.5799 | 0.7326 | 0.5648–0.5957 |
| TF-IDF + linear SVM | 0.6203 | 0.7872 | 0.6027–0.6359 |
| DistilBERT, unweighted (chosen on validation) | 0.6758 | 0.8075 | 0.6512–0.6968 |
| DistilBERT, class-weighted | 0.6576 | 0.7733 | 0.6365–0.6777 |

On the 18,318 test listings (10 classes), the SVM is higher than logistic regression on macro-F1 and accuracy and has the higher F1 on every one of the ten classes (checked against the saved predictions, our arithmetic); the paired interval of the macro-F1 gap is +0.029 to +0.052. The unweighted DistilBERT, chosen on validation before any test score existed, is 0.0555 above the SVM (paired interval 0.0325 to 0.0763) and 0.0960 above logistic regression (0.0729 to 0.1186). The class-weighted setting is 0.0182 below the unweighted model (paired interval −0.0343 to −0.0018), so class weights did not help here. The largest DistilBERT gains over the SVM are on spandex (+0.137) and metal (+0.297; per-class table in Appendix B, differences our arithmetic). Cotton and polyester are confused with each other 1,221 times (6.7% of the test set, our arithmetic; confusion matrix in Appendix B).

![Test F1 per material class for three Task A models (TF-IDF logistic regression, TF-IDF linear SVM, unweighted DistilBERT) on the 18,318 test listings (`results/material_per_class_f1.png`).](../../results/material_per_class_f1.png){width=45%}

Among these three models, DistilBERT has the highest F1 on 9 of the 10 classes; the SVM wins wool (0.605 against 0.593). The scores are lowest on the smallest classes: metal (27 test listings) is 0.224, 0.227, and 0.524 and spandex 0.324, 0.353, and 0.490 for logistic regression, the SVM, and DistilBERT, and with so few test rows (64 for rubber) these per-class values are noisy.

On Task B, XGBoost has RMSE 0.4761 (interval 0.4715–0.4808) against 0.4955 for the weighted mean baseline, a gain of 3.9% (our arithmetic from the rounded table values; Table B.1), and the random forest is worse at 0.5044. The paired RMSE interval is −0.0208 to −0.0180 for XGBoost minus the baseline and +0.007 to +0.012 for the random forest.

For Task C, DistilBERT fine-tuned on SST-2 agrees with the lexicon on 85.3% of the 146,981 polar sentences (Cohen's kappa 0.617). On the 3,093 test products (Table B.2), XGBoost did not beat the mean baseline on material sentiment (RMSE 0.7% worse, MAE 0.5% better): the paired intervals for XGBoost minus baseline, −0.0008 to +0.0045 in RMSE and −0.0036 to +0.0014 in MAE, both include zero, while on the same products it improves the star average by 4.4% in RMSE.

The working application is a Streamlit demo that loads the calibrated linear SVM and returns the top three materials with probabilities for a listing; the model scores macro-F1 0.643 and accuracy 0.7976 on the 18,318 test listings (`results/demo_model.csv`).

![Streamlit demo (calibrated linear SVM) on its built-in example, a Maxi skirt listing: rayon 91%, polyester 7%, cotton 1%.](../assets/demo_screenshot.png){width=35%}

Could we have done better? Probably, in three ways. DistilBERT had one seed per setting, a capped epoch search, and truncated inputs (1,719.8 s on a GPU for the two settings); the linear models were scored once without tuning, on one fixed split; and Task C uses a lexicon, checked only against another model, where hand-labeled material sentences would give a better target.
