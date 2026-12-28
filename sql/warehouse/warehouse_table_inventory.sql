USE ecommerce_warehouse;

SHOW TABLES;

SELECT
    'dim_customers' AS table_name, COUNT(*) AS total_records
FROM dim_customers

UNION ALL SELECT 'dim_products', COUNT(*) FROM dim_products

UNION ALL SELECT 'dim_sellers', COUNT(*) FROM dim_sellers

UNION ALL SELECT 'dim_order_status', COUNT(*) FROM dim_order_status

UNION ALL SELECT 'dim_date', COUNT(*) FROM dim_date

UNION ALL SELECT 'fact_order_items', COUNT(*) FROM fact_order_items

UNION ALL SELECT 'fact_order_payments', COUNT(*) FROM fact_order_payments

UNION ALL SELECT 'fact_order_reviews', COUNT(*) FROM fact_order_reviews;