import pandas as pd
from sqlalchemy import create_engine, URL, inspect
from getpass import getpass
from pathlib import Path

# 1. Locate CSV file
csv_path = Path("../datasets/olist_orders_dataset.csv")

# 2. Read CSV
df = pd.read_csv(csv_path)

print("Orders CSV loaded successfully!")
print("Total records:", len(df))
print(df.head())

# 3. MySQL credentials
username = input("Enter MySQL username: ")
password = getpass("Enter MySQL password: ")

# 4. Connect to MySQL
connection_url = URL.create(
    drivername="mysql+pymysql",
    username=username,
    password=password,
    host="localhost",
    port=3306,
    database="ecommerce_staging"
)

engine = create_engine(connection_url)

# 5. Check table
inspector = inspect(engine)

if inspector.has_table("orders"):
    print("Orders table already exists. Import cancelled.")
else:
    df.to_sql(
        name="orders",
        con=engine,
        if_exists="fail",
        index=False,
        chunksize=1000
    )

    print("Orders imported successfully!")

engine.dispose()