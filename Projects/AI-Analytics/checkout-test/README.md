# Should the checkout variant launch?

Hold the rollout. Purchase conversion increased 0.80 percentage points, but the refund increase could be as high as 0.41 points. The interval for kept purchases includes zero.

![Analysis results](report.png)

## Method

Check allocation against a 50/50 split. Use two-sided pooled proportion tests and unpooled 95% Wald intervals. Launch requires a positive lower bound on purchase lift and an upper bound below +0.20 percentage points for refunds per visitor. Kept purchases are exploratory.

## What could change the decision?

Investigate refunds and wait for mature follow-up in any replication. The intervals are per metric and assume independent randomized visitors.

**Data** · Simulated fixed-horizon trial of 40,000 visitors with one possible purchase per visitor and a common refund window.

[Source code](run.py) · [Full results](results.txt) · [Setup](../README.md#reproduce-the-reports)
