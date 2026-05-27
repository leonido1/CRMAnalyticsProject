-- Monthly revenue and order volume (completed orders only)
SELECT
    DATE_TRUNC('month', order_date)::date AS month,
    COUNT(*) AS order_count,
    SUM(amount) AS total_revenue
FROM fact_orders
WHERE status = 'completed'
GROUP BY 1
ORDER BY 1;

-- Top customers by completed revenue
SELECT
    c.customer_id,
    c.first_name,
    c.last_name,
    SUM(o.amount) AS lifetime_value
FROM dim_customers c
JOIN fact_orders o ON c.customer_id = o.customer_id
WHERE o.status = 'completed'
GROUP BY c.customer_id, c.first_name, c.last_name
ORDER BY lifetime_value DESC;

-- Channel performance from CRM events
SELECT
    channel,
    COUNT(*) AS total_events,
    SUM(CASE WHEN event_type = 'deal_won' THEN 1 ELSE 0 END) AS won_events
FROM fact_crm_events
GROUP BY channel
ORDER BY total_events DESC;
