import pandas as pd

# Dataset location
data_folder = "../datasets"

# Load datasets
customers = pd.read_csv(
    f"{data_folder}/olist_customers_dataset.csv"
)

orders = pd.read_csv(
    f"{data_folder}/olist_orders_dataset.csv"
)

order_items = pd.read_csv(
    f"{data_folder}/olist_order_items_dataset.csv"
)

products = pd.read_csv(
    f"{data_folder}/olist_products_dataset.csv"
)

payments = pd.read_csv(
    f"{data_folder}/olist_order_payments_dataset.csv"
)

reviews = pd.read_csv(
    f"{data_folder}/olist_order_reviews_dataset.csv"
)

sellers = pd.read_csv(
    f"{data_folder}/olist_sellers_dataset.csv"
)

categories = pd.read_csv(
    f"{data_folder}/product_category_name_translation.csv"
)


# Function to analyse relationships
def check_relationship(name, parent, child, parent_key, child_key):

    print("\n" + "=" * 60)
    print(name)
    print("=" * 60)

    print("Parent records:", len(parent))
    print("Child records:", len(child))

    print(
        "Unique parent keys:",
        parent[parent_key].nunique()
    )

    print(
        "Unique child keys:",
        child[child_key].nunique()
    )

    # Check unmatched foreign keys
    unmatched = child[
        ~child[child_key].isin(parent[parent_key])
    ]

    print("Unmatched child records:", len(unmatched))


# Customer -> Orders
check_relationship(
    "Customers -> Orders",
    customers,
    orders,
    "customer_id",
    "customer_id"
)

# Orders -> Order Items
check_relationship(
    "Orders -> Order Items",
    orders,
    order_items,
    "order_id",
    "order_id"
)

# Orders -> Payments
check_relationship(
    "Orders -> Payments",
    orders,
    payments,
    "order_id",
    "order_id"
)

# Orders -> Reviews
check_relationship(
    "Orders -> Reviews",
    orders,
    reviews,
    "order_id",
    "order_id"
)

# Products -> Order Items
check_relationship(
    "Products -> Order Items",
    products,
    order_items,
    "product_id",
    "product_id"
)

# Sellers -> Order Items
check_relationship(
    "Sellers -> Order Items",
    sellers,
    order_items,
    "seller_id",
    "seller_id"
)


# Check product categories
print("\n" + "=" * 60)
print("PRODUCT CATEGORY ANALYSIS")
print("=" * 60)

category_check = products.merge(
    categories,
    on="product_category_name",
    how="left"
)

print(
    "Products without English category:",
    category_check[
        "product_category_name_english"
    ].isnull().sum()
)

print("\nAnalysis completed!")