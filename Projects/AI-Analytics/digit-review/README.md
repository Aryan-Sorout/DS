# When should a digit go to human review?

The SVM correctly classified 98.22% of test images, versus 96.89% for logistic regression. A cutoff of 0.64 sent 18 images to review and left two errors among 432 accepted images.

![Analysis results](report.png)

## Method

Reserve 25% for testing and split the remainder into training and validation sets. Compare logistic regression with a radial basis SVM. Scan confidence cutoffs in increments of 0.01 on validation data, choosing the first that reaches 99.5% accuracy among accepted samples. The chart explores the test tradeoff after selection.

## What could change the decision?

Two errors are too few to establish a production guarantee. Validate on unseen writers and measure review costs before automating.

**Data** · [UCI handwritten digits](https://archive.ics.uci.edu/dataset/80/optical+recognition+of+handwritten+digits) via scikit-learn, 1,797 images at 8 × 8 pixels.

[Source code](run.py) · [Full results](results.txt) · [Setup](../README.md#reproduce-the-reports)
