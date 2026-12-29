-- SQLite. Input is one row per month in YYYY-MM order.
WITH metrics AS (
    SELECT month, orders, revenue_usd,
           1.0 * revenue_usd / NULLIF(orders, 0) AS aov
    FROM monthly
), changes AS (
    SELECT *,
           LAG(orders) OVER w AS previous_orders,
           LAG(revenue_usd) OVER w AS previous_revenue,
           LAG(aov) OVER w AS previous_aov
    FROM metrics
    WINDOW w AS (ORDER BY month)
)
SELECT month, orders, revenue_usd, ROUND(aov, 2) AS avg_order_usd,
       ROUND(100.0 * (orders - previous_orders) / NULLIF(previous_orders, 0), 1) AS orders_pct,
       ROUND(100.0 * (revenue_usd - previous_revenue) / NULLIF(previous_revenue, 0), 1) AS revenue_pct,
       ROUND(100.0 * (aov - previous_aov) / NULLIF(previous_aov, 0), 1) AS avg_order_pct
FROM changes
ORDER BY month;
