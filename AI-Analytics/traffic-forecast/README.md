# How many passengers should planners expect?

Across five annual forecasts, mean absolute error fell about 30%. In 1958 the trend model missed by 43,000 passengers per month on average, over three times the seasonal baseline error.

![Analysis results](report.png)

## Method

Fit a linear trend and month indicators to log counts with ridge regularization. Predict twelve months at once, then expand training by one year. Compare each prediction with the same month one year earlier.

## What could change the decision?

Only five forecast origins are available. Monitor recent trend errors and test a damped trend before using the model for capacity decisions.

**Data** · [AirPassengers](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/AirPassengers.html), monthly totals in thousands from 1949 through 1960.

[Source code](run.py) · [Full results](results.txt) · [Setup](../README.md#reproduce-the-reports)
