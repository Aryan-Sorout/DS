WITH active AS (
  SELECT DISTINCT customer, month FROM orders WHERE status = 'paid'
), first_paid AS (
  SELECT customer, MIN(month) AS cohort FROM active GROUP BY customer
), sizes AS (
  SELECT cohort, COUNT(*) AS customers FROM first_paid GROUP BY cohort
), ages(age) AS (VALUES (0),(1),(2),(3),(4),(5)),
counts AS (
  SELECT cohort, month - cohort AS age, COUNT(*) AS retained
  FROM active JOIN first_paid USING(customer)
  GROUP BY cohort, month - cohort
)
SELECT cohort, age, customers, COALESCE(retained,0) AS repeat_buyers,
       ROUND(100.0 * COALESCE(retained,0) / customers,1) AS pct
FROM sizes CROSS JOIN ages LEFT JOIN counts USING(cohort,age)
WHERE cohort + age <= :last_complete_month
ORDER BY cohort, age
