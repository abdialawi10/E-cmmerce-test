-- Funnel and A/B test analysis

SELECT
    variant,
    COUNT(*) AS sessions,
    SUM(CASE WHEN product_view = 1 THEN 1 ELSE 0 END) AS product_views,
    SUM(CASE WHEN add_to_cart = 1 THEN 1 ELSE 0 END) AS carts,
    SUM(CASE WHEN checkout = 1 THEN 1 ELSE 0 END) AS checkouts,
    SUM(CASE WHEN purchase = 1 THEN 1 ELSE 0 END) AS purchases,
    ROUND(1.0 * SUM(CASE WHEN purchase = 1 THEN 1 ELSE 0 END) / COUNT(*), 4) AS conversion_rate,
    ROUND(SUM(revenue), 2) AS revenue
FROM funnel_sessions
GROUP BY variant;

-- Break down performance by device
SELECT
    variant,
    device,
    COUNT(*) AS sessions,
    ROUND(AVG(CASE WHEN purchase = 1 THEN 1.0 ELSE 0 END), 4) AS conversion_rate
FROM funnel_sessions
GROUP BY variant, device
ORDER BY variant, conversion_rate DESC;
