🛒 Olist E-Commerce Business Intelligence Project

End-to-End Data Analytics | Python | MySQL | SQL | Power BI

An end-to-end Business Intelligence project developed using the Olist Brazilian E-Commerce dataset. This project focuses on transforming raw e-commerce data into a structured MySQL data warehouse and developing interactive Power BI dashboards to explore business performance and generate meaningful insights.

⸻

📌 Project Overview

The main objective of this project is to develop a Business Intelligence solution that transforms raw e-commerce data into meaningful business insights.

The project covers the major stages of a BI workflow:

* Data exploration and analysis using Python.
* Loading CSV datasets into MySQL staging tables.
* Developing a structured MySQL data warehouse.
* Designing a Star Schema with fact and dimension tables.
* Performing data quality and relationship validation.
* Developing interactive dashboards using Microsoft Power BI.

⸻

🎯 Project Objectives

* Analyze e-commerce sales and business performance.
* Understand customer purchasing behaviour.
* Evaluate product category performance.
* Analyze seller performance and geographical distribution.
* Explore payment methods and order statuses.
* Develop an analytical data warehouse.
* Present business information through interactive visualizations.

⸻

🛠️ Technologies Used

Technology	Purpose
Python	Data exploration and CSV data loading
MySQL	Data storage and data warehousing
SQL	Data transformation and validation
Microsoft Power BI	Interactive dashboards and visualization
DAX	Measures and analytical calculations
Star Schema	Dimensional data modeling
Git & GitHub	Version control and project documentation

⸻

📂 Dataset Information

This project uses the Olist Brazilian E-Commerce dataset.

The project includes nine datasets:

Dataset	Description
Customers	Customer information
Geolocation	Geographic information
Order Items	Products associated with orders
Order Payments	Payment information
Order Reviews	Customer reviews and ratings
Orders	Order details and status
Products	Product information
Sellers	Seller information
Product Category Translation	Product category translations

The datasets are organized inside the datasets/ directory.

Dataset source: Olist Brazilian E-Commerce Public Dataset (Kaggle).

⸻

🏗️ Project Architecture

The project follows an end-to-end Business Intelligence workflow.

Data Pipeline

1. Data Source

Raw CSV files from the Olist e-commerce dataset.

2. Data Processing – Python

* Data exploration
* Missing value analysis
* Duplicate analysis
* Relationship analysis
* CSV data loading

3. Staging Layer – MySQL

Raw datasets are loaded into the ecommerce_staging database.

Staging tables:

* customers
* geolocation
* order_items
* order_payments
* order_reviews
* orders
* products
* sellers
* category_translation

4. Data Warehouse – MySQL

The ecommerce_warehouse database contains fact and dimension tables designed for analytical reporting.

5. Visualization – Power BI

The warehouse is connected to Power BI to develop interactive dashboards and business reports.

⸻

🗄️ Data Warehouse Design

The data warehouse follows a Star Schema approach.

Dimension Tables

Table	Description
dim_customers	Customer information
dim_products	Product information
dim_sellers	Seller information
dim_date	Date dimension
dim_order_status	Order status information

Fact Tables

Table	Description
fact_order_items	Order item transactions
fact_order_payments	Order payment transactions
fact_order_reviews	Order review information

Warehouse Record Counts

The following counts were recorded during warehouse validation.

Table	Records
dim_customers	99,441
dim_products	32,951
dim_sellers	3,095
dim_order_status	8
dim_date	774
fact_order_items	112,650
fact_order_payments	103,886
fact_order_reviews	99,224

⸻

🔍 Data Quality and Validation

Data quality checks were performed during the data preparation and warehouse development stages.

The validation process included:

* Record count verification.
* Missing value identification.
* Duplicate record investigation.
* Primary key and foreign key relationship checks.
* Fact-to-dimension relationship validation.
* Warehouse data consistency checks.

Validation result:

The fact_order_items table contained 112,650 records, with zero unmatched dimension keys across the five tested dimension relationships.

⸻

📊 Power BI Dashboard

The Power BI report contains four analytical pages.

1. Executive Overview

Provides a high-level overview of overall e-commerce performance.

Key metrics and visualizations:

* Total Sales
* Total Orders
* Total Customers
* Average Order Value
* Monthly Sales Trend
* Sales by Product Category
* Orders by Status
* Payment Distribution

2. Sales Performance

Focuses on understanding sales performance, revenue trends and order-related business metrics.

3. Customer Analysis

Explores customer distribution, purchasing behaviour and customer review information.

4. Product & Seller Performance

Analyzes product category performance and seller-related business information.

Key visualizations:

* Top 10 Product Categories by Sales
* Top 10 Sellers by Sales
* Products by Category
* Seller Distribution by State
* Average Product Price by Category
* Freight Cost by Product Category

⸻

📁 Project Structure

EcommerceBusiness-Intelligence/
│
├── README.md
│
├── datasets/
│   ├── customers dataset
│   ├── geolocation dataset
│   ├── order item dataset
│   ├── order payment details
│   ├── order review dataset
│   ├── orders dataset
│   ├── products dataset
│   ├── seller details
│   └── product category name
│
├── python/
│   ├── data_exploration.py
│   ├── relationship_analysis.py
│   └── data_loading.py
│
├── sql/
│   ├── 01_database_setup.sql
│   │
│   ├── staging/
│   │   ├── 01_staging_table_inventory.sql
│   │   └── 02_staging_data_quality.sql
│   │
│   ├── warehouse/
│   │   ├── 01_warehouse_table_inventory.sql
│   │   ├── 02_dimension_tables.sql
│   │   ├── 03_fact_tables.sql
│   │   └── 04_foreign_keys.sql
│   │
│   ├── transformations/
│   │   ├── 01_load_dimensions.sql
│   │   └── 02_load_fact_tables.sql
│   │
│   └── data_quality_checks/
│       ├── 01_record_count_validation.sql
│       ├── 02_fact_relationship_validation.sql
│       └── 03_foreign_key_validation.sql
│
├── powerbi/
│   └── Olist_Ecommerce_BI_Dashboard.pbix
│
├── screenshots/
│   ├── executive_overview.png
│   ├── sales_performance.png
│   ├── customer_analysis.png
│   └── product_seller_performance.png
│
└── docs/
    └── architecture.jpg

⸻

⚙️ Project Setup

Prerequisites

* Python
* MySQL Server
* MySQL Workbench
* Microsoft Power BI Desktop
* Git

Step 1 – Clone the Repository

git clone https://github.com/NimsaraPrabodani/EcommerceBusiness-Intelligence.git

Step 2 – Navigate to the Project

cd EcommerceBusiness-Intelligence

Step 3 – Set Up Python Environment

python3 -m venv .venv

Activate the environment on macOS:

source .venv/bin/activate

Install the dependencies required by the actual Python scripts.

Step 4 – Set Up MySQL

Create the staging and warehouse databases using the SQL scripts provided in the sql/ directory.

CREATE DATABASE ecommerce_staging;
CREATE DATABASE ecommerce_warehouse;

Load the datasets into the staging layer and prepare the warehouse using the corresponding transformation scripts.

Step 5 – Open Power BI

Open the Power BI report from the powerbi/ directory and configure the MySQL connection using your own database credentials.

⸻

📚 Key Learning Outcomes

Through this project, I gained practical experience in:

* Working with real-world e-commerce datasets.
* Exploring and understanding relational data.
* Using Python for data exploration and loading.
* Writing SQL queries for data validation.
* Developing a dimensional data warehouse.
* Understanding Star Schema modeling.
* Creating DAX measures.
* Building interactive Power BI dashboards.
* Connecting MySQL databases with Power BI.

⸻

🚀 Future Improvements

* Develop additional business performance metrics.
* Improve customer segmentation analysis.
* Enhance data warehouse relationships.
* Introduce automated data refresh workflows.
* Explore predictive analytics and machine learning.

⸻

👩‍💻 Author

Nimsara Prabodani

Business Intelligence | Data Analytics | Python | SQL | Power BI

GitHub: https://github.com/NimsaraPrabodani

⸻

⭐ Acknowledgements

Thanks to Olist for providing the Brazilian E-Commerce Public Dataset, which made this project possible.

If you find this project useful, feel free to explore the repository and share your feedback.
