import os, pandas as pd, sqlalchemy

POSTGRES_URL = os.getenv("POSTGRES_URL")

orders = pd.read_csv("data/synthetic/orders.csv", parse_dates=["order_date"])
customers = pd.read_csv("data/synthetic/customers.csv")
products = pd.read_csv("data/synthetic/products.csv")

dim_customers = customers.drop_duplicates().reset_index(drop=True)
dim_customers["customer_key"] = dim_customers.index + 1

dim_products = products.drop_duplicates().reset_index(drop=True)
dim_products["product_key"] = dim_products.index + 1

dim_date = (
    pd.DataFrame({"order_date": pd.date_range(orders["order_date"].min(), orders["order_date"].max())})
)
dim_date["date_key"] = dim_date.index + 1
dim_date["year"] = dim_date["order_date"].dt.year
dim_date["month"] = dim_date["order_date"].dt.month
dim_date["month_name"] = dim_date["order_date"].dt.strftime("%b")

fact_sales = (
    orders.merge(dim_customers, on="customer_id", how="left")
    .merge(dim_products, on="product_id", how="left")
    .merge(dim_date, on="order_date", how="left")
)
fact_sales = fact_sales[["order_id", "date_key", "customer_key", "product_key", "quantity", "revenue"]]

engine = sqlalchemy.create_engine(POSTGRES_URL)
dim_customers.to_sql("dim_customers", con=engine, if_exists="replace", index=False)
dim_products.to_sql("dim_products", con=engine, if_exists="replace", index=False)
dim_date.to_sql("dim_date", con=engine, if_exists="replace", index=False)
fact_sales.to_sql("fact_sales", con=engine, if_exists="replace", index=False)
print("✅ Star schema successfully built and loaded into PostgreSQL.")
