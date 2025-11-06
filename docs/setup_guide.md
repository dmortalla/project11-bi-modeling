# Setup Guide: Dimensional Data Modeling

## Prerequisites
- PostgreSQL instance (e.g., Neon.tech or ElephantSQL)
- Power BI Desktop / Service
- GitHub account

## Steps
1. Use provided synthetic CSVs in `data/synthetic/`.
2. Add PostgreSQL connection string to GitHub Secrets as `POSTGRES_URL`.
3. Run ETL script manually or let GitHub Action schedule daily refresh.
4. Connect Power BI to PostgreSQL tables.
5. Build relationships and create visuals in Power BI.
6. Optionally swap in Kaggle or Maven datasets (see `data/real_world_sources.md`).
