import pandas as pd
from sqlalchemy import create_engine, URL, inspect
from getpass import getpass
from pathlib import Path
import time

# ==========================================
# 1. PROJECT CONFIGURATION
# ==========================================

DATASET_FOLDER = Path("../datasets")

DATABASE_NAME = "ecommerce_staging"

# All Olist datasets
datasets = {
    "customers": "olist_customers_dataset.csv",
    "orders": "olist_orders_dataset.csv",
    "order_items": "olist_order_items_dataset.csv",
    "products": "olist_products_dataset.csv",
    "order_payments": "olist_order_payments_dataset.csv",
    "order_reviews": "olist_order_reviews_dataset.csv",
    "sellers": "olist_sellers_dataset.csv",
    "geolocation": "olist_geolocation_dataset.csv",
    "category_translation": "product_category_name_translation.csv"
}

# ==========================================
# 2. MYSQL CONNECTION
# ==========================================

print("=" * 60)
print("OLIST DATASET IMPORT PROCESS")
print("=" * 60)

username = input("Enter MySQL username: ")
password = getpass("Enter MySQL password: ")

connection_url = URL.create(
    drivername="mysql+pymysql",
    username=username,
    password=password,
    host="localhost",
    port=3306,
    database=DATABASE_NAME
)

engine = create_engine(connection_url)

# ==========================================
# 3. IMPORT DATASETS
# ==========================================

results = []

for table_name, file_name in datasets.items():

    print("\n" + "=" * 60)
    print(f"Processing: {table_name}")
    print("=" * 60)

    file_path = DATASET_FOLDER / file_name

    try:

        # Check CSV file
        if not file_path.exists():
            print("ERROR: CSV file not found!")
            results.append((table_name, "File not found", 0))
            continue

        # Check whether table already exists
        inspector = inspect(engine)

        if inspector.has_table(table_name):
            print(f"SKIPPED: Table '{table_name}' already exists.")
            results.append((table_name, "Already exists", 0))
            continue

        # Extract
        start_time = time.time()

        print("Reading CSV file...")

        df = pd.read_csv(file_path, low_memory=False)

        record_count = len(df)

        print(f"Records found: {record_count:,}")
        print("Loading data into MySQL...")

        # Load
        df.to_sql(
            name=table_name,
            con=engine,
            if_exists="fail",
            index=False,
            chunksize=5000
        )

        elapsed_time = round(time.time() - start_time, 2)

        print(f"SUCCESS: {table_name} imported!")
        print(f"Records imported: {record_count:,}")
        print(f"Time taken: {elapsed_time} seconds")

        results.append((table_name, "Success", record_count))

        del df

    except Exception as e:

        print(f"ERROR importing {table_name}: {e}")

        results.append((table_name, "Failed", 0))


# ==========================================
# 4. IMPORT SUMMARY
# ==========================================

print("\n\n")
print("=" * 70)
print("DATASET IMPORT SUMMARY")
print("=" * 70)

print(f"{'TABLE NAME':<25} {'STATUS':<20} {'RECORDS':>15}")
print("-" * 70)

for table, status, count in results:
    print(f"{table:<25} {status:<20} {count:>15,}")

print("-" * 70)

successful = sum(1 for _, status, _ in results if status == "Success")

print(f"\nSuccessfully imported: {successful}/{len(datasets)} datasets")

engine.dispose()

print("\nImport process completed!")