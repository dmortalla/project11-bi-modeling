# Real-World Dataset Options

If you prefer to use real data instead of synthetic samples, the following datasets are schema-compatible:

1. **Kaggle:** [Superstore Sales Dataset](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final)
   - Tables: Orders, Customers, Products

2. **Maven Analytics:** [Retail Sales Dataset](https://mavenanalytics.io/data-playground)
   - Search: "Retail Sales" or "Superstore"

3. **Google BigQuery:** Public dataset `bigquery-public-data.samples.superstore`
   - Use via GCP console or Python client.

These sources map directly to:
- `orders.csv` → transactional data
- `customers.csv` → customer info
- `products.csv` → product catalog
