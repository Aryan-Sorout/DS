# Aryan Sorout | Applied AI & analytics

Five reproducible case studies in model evaluation, forecasting and product decisions. Each folder contains source code, a chart and the complete numerical report.

| Project | Method | Main finding |
| --- | --- | --- |
| [Handwritten digit review](digit-review) | SVM, logistic regression, confidence thresholds | 432 of 450 digits accepted automatically with two errors |
| [Air traffic forecasting](traffic-forecast) | Rolling backtest, ridge regression | Monthly error fell from 38,400 to 26,900 passengers on average |
| [Wine chemistry segmentation](wine-segments) | K-means, bootstrap stability | Three groups were the most reproducible across resamples |
| [Customer retention](retention-sql) | SQLite, cohort analysis | A simulated drop in repeat purchases emerges in cohort seven |
| [Checkout experiment](checkout-test) | A/B testing, confidence intervals | Simulated refunds breached the launch guardrail |

![Year-by-year forecast comparison](traffic-forecast/report.png)

## Reproduce the reports

Use Python 3.12 in a virtual environment. All datasets are bundled or generated locally. No API keys are required.

```sh
python -m pip install -r requirements.txt
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python charts.py
```

Run one analysis with `python digit-review/run.py` or replace the folder name. The two product studies use simulated data. Their results illustrate decision methods and do not measure commercial impact.
