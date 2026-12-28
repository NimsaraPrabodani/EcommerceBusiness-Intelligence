USE ecommerce_warehouse;

SELECT
    COUNT(*) AS total_fact_rows,

    SUM(dc.customer_key IS NULL) AS missing_customers,

    SUM(dp.product_key IS NULL) AS missing_products,

    SUM(ds.seller_key IS NULL) AS missing_sellers,

    SUM(dd.date_key IS NULL) AS missing_dates,

    SUM(dos.status_key IS NULL) AS missing_statuses

FROM fact_order_items f

LEFT JOIN dim_customers dc
    ON f.customer_key = dc.customer_key

LEFT JOIN dim_products dp
    ON f.product_key = dp.product_key

LEFT JOIN dim_sellers ds
    ON f.seller_key = ds.seller_key

LEFT JOIN dim_date dd
    ON f.order_date_key = dd.date_key

LEFT JOIN dim_order_status dos
    ON f.status_key = dos.status_key;