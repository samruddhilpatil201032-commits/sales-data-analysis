"""
Sales Data Analysis
Tools: Python, Pandas, NumPy, Matplotlib (works in Google Colab)

Put your CSV file(s) in a folder called `data/`.
Expected columns (rename in COLUMN_MAP if yours differ):
    Order Date, Product, City, Quantity, Price
If no CSVs are found, a small sample dataset is generated so the script still runs.
"""

import glob
import os

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

DATA_DIR = "data"
OUTPUT_DIR = "charts"

# Map YOUR column names -> standard names used below
COLUMN_MAP = {
    "Order Date": "date",
    "Product": "product",
    "City": "city",
    "Quantity": "quantity",
    "Quantity Ordered": "quantity",
    "Price": "price",
    "Price Each": "price",
}


# ---------- 1. Load & combine ----------
def make_sample_data(n=1500, seed=42):
    rng = np.random.default_rng(seed)
    products = {"Laptop": 800, "Phone": 600, "Headphones": 120,
                "Monitor": 250, "Keyboard": 60, "Mouse": 25}
    cities = ["Mumbai", "Pune", "Delhi", "Bengaluru", "Chennai"]
    dates = pd.to_datetime("2025-01-01") + pd.to_timedelta(
        rng.integers(0, 365, n), unit="D")
    prod = rng.choice(list(products), n)
    return pd.DataFrame({
        "Order Date": dates,
        "Product": prod,
        "City": rng.choice(cities, n),
        "Quantity": rng.integers(1, 5, n),
        "Price": [products[p] for p in prod],
    })


def upload_csv():
    """Colab: choose CSV file(s) from your computer and put them in data/."""
    from google.colab import files as colab_files
    os.makedirs(DATA_DIR, exist_ok=True)
    uploaded = colab_files.upload()
    for name in uploaded:
        os.replace(name, f"{DATA_DIR}/{name}")


def load_data():
    os.makedirs(DATA_DIR, exist_ok=True)
    if not glob.glob(os.path.join(DATA_DIR, "*.csv")):
        upload_csv()  # asks you to choose sales_data.csv
    files = glob.glob(os.path.join(DATA_DIR, "*.csv"))
    if files:
        print(f"Found {len(files)} CSV file(s). Combining...")
        return pd.concat((pd.read_csv(f) for f in files), ignore_index=True)
    print("No CSVs found in 'data/'. Using generated sample data.")
    return make_sample_data()


# ---------- 2. Clean ----------
def clean_data(df):
    df = df.rename(columns=COLUMN_MAP)
    print("\nMissing values before cleaning:\n", df.isna().sum())

    df = df.drop_duplicates()
    df = df.dropna(how="all")

    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
    df["price"] = pd.to_numeric(df["price"], errors="coerce")

    # Rows without a date, product or city can't be analysed
    df = df.dropna(subset=["date", "product", "city"])
    # Fill missing numbers sensibly
    df["quantity"] = df["quantity"].fillna(df["quantity"].median())
    df["price"] = df["price"].fillna(df.groupby("product")["price"].transform("median"))
    df = df.dropna(subset=["price"])

    df["revenue"] = df["quantity"] * df["price"]
    df["month"] = df["date"].dt.to_period("M").astype(str)
    df["city"] = df["city"].astype(str).str.strip().str.title()

    print(f"\nClean dataset: {df.shape[0]} rows")
    return df


# ---------- 3. Analyse ----------
def analyse(df):
    monthly = df.groupby("month")["revenue"].sum()
    top_products = (df.groupby("product")["quantity"].sum()
                    .sort_values(ascending=False))
    by_city = df.groupby("city")["revenue"].sum().sort_values(ascending=False)

    print("\n--- Key Insights ---")
    print(f"Total revenue     : {df['revenue'].sum():,.0f}")
    print(f"Best month        : {monthly.idxmax()} ({monthly.max():,.0f})")
    print(f"Worst month       : {monthly.idxmin()} ({monthly.min():,.0f})")
    print(f"Top product       : {top_products.idxmax()} ({int(top_products.max())} units)")
    print(f"Top city          : {by_city.idxmax()} ({by_city.max():,.0f})")
    return monthly, top_products, by_city


# ---------- 4. Charts ----------
def make_charts(monthly, top_products, by_city):
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    plt.figure(figsize=(10, 5))
    plt.plot(monthly.index, monthly.values, marker="o")
    plt.title("Monthly Sales Revenue")
    plt.xlabel("Month")
    plt.ylabel("Revenue")
    plt.xticks(rotation=45)
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/monthly_sales.png")
    plt.show()

    plt.figure(figsize=(8, 5))
    top_products.head(10).plot(kind="bar", color="teal")
    plt.title("Top-Selling Products (Units Sold)")
    plt.xlabel("Product")
    plt.ylabel("Units")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/top_products.png")
    plt.show()

    plt.figure(figsize=(8, 5))
    by_city.plot(kind="bar", color="orange")
    plt.title("Sales Revenue by City")
    plt.xlabel("City")
    plt.ylabel("Revenue")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/sales_by_city.png")
    plt.show()


def main():
    df = clean_data(load_data())
    monthly, top_products, by_city = analyse(df)
    make_charts(monthly, top_products, by_city)
    df.to_csv("cleaned_sales_data.csv", index=False)
    print("\nSaved cleaned data and charts.")


if __name__ == "__main__":
    main()
