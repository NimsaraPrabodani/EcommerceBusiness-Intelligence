import pandas as pd
from sqlalchemy import create_engine, URL, inspect
from getpass import getpass
from pathlib import Path

# 1. Find the CSV file
csv_path = Path("../datasets/olist_customers_dataset.csv")

# 2. Read the CSV file
df = pd.read_csv(csv_path)

print("CSV loaded successfully!")
print("Number of records:", len(df))
print(df.head())

# 3. Get MySQL credentials
username = input("Enter MySQL username: ")
password = getpass("Enter MySQL password: ")

# 4. Connect to ecommerce_staging
connection_url = URL.create(
    drivername="mysql+pymysql",
    username=username,
    password=password,
    host="localhost",
    port=3306,
    database="ecommerce_staging"
)

engine = create_engine(connection_url)

# 5. Check whether the table already exists
inspector = inspect(engine)

if inspector.has_table("customers"):
    print("The customers table already exists. Import cancelled.")
else:
    # 6. Import CSV into MySQL
    df.to_sql(
        name="customers",
        con=engine,
        if_exists="fail",
        index=False,
        chunksize=1000
    )

    print("Customers imported successfully!")

# 7. Close connection
engine.dispose()