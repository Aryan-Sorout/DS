# Can chemistry recover wine cultivars?

Three clusters led on silhouette (0.285) and stability (median ARI 0.933). Agreement with cultivar labels reached 0.897. The largest group had below-average alcohol and color intensity.

![Analysis results](report.png)

## Method

Standardize each measurement. Select among two to seven clusters by silhouette score. Refit on 20 bootstrap samples per candidate and measure agreement with the original partition using adjusted Rand index (ARI). Cultivar labels enter only for the final external comparison.

## What could change the decision?

The modest silhouette suggests overlap. Resampling uses the same standardized population, so independent harvests would be a stronger test.

**Data** · [UCI Wine](https://archive.ics.uci.edu/dataset/109/wine) via scikit-learn, 178 samples and 13 chemical measurements.

[Source code](run.py) · [Full results](results.txt) · [Setup](../README.md#reproduce-the-reports)
