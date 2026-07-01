import pandas as pd

name = "sales_data.csv"

def load_file(name):
    try:
        return pd.read_csv(name)
    except FileNotFoundError:
        raise SystemExit(f"could not find the file {name} ")

def clean_data(df):
    print(df.head())
    df.info()
    df["date"] = pd.to_datetime(df["date"])
    nulls = df.isnull().sum().sum()
    print(f'total null vlaues in file are {nulls}')
    return df


def add_features(df):
    df["revenue"] = df["quantity"]*df["unit_price"]
    df["month"]= df["date"].dt.to_period("M")
    return df


def analyze(df):
    revenue_by_product = df.groupby("product")["revenue"].sum().sort_values(ascending = False)
    revenue_by_category = df.groupby("category")["revenue"].sum().sort_values(ascending = False)
    revenue_by_region = df.groupby("region")["revenue"].sum().sort_values(ascending = False)
    revenue_by_month = df.groupby("month")["revenue"].sum().sort_index()
    return revenue_by_product,revenue_by_category,revenue_by_region,revenue_by_month


import matplotlib.pyplot as plt

def make_charts(by_product, by_region, by_month):
    charts = [
        {"data": by_product, "title": "Revenue by Product (2025)",
         "kind": "barh", "file": "revenue_by_product.png"},
        {"data": by_region,  "title": "Revenue by Region (2025)",
         "kind": "bar",  "file": "revenue_by_region.png"},
        {"data": by_month,   "title": "Monthly Revenue (2025)",
         "kind": "line", "file": "revenue_by_month.png"},
    ]

    for cfg in charts:
        data = cfg["data"]
        fig, ax = plt.subplots(figsize=(10, 6))

        if cfg["kind"] == "barh":
            d = data.sort_values()              # biggest bar on top
            ax.barh(d.index.astype(str), d.values, color="#4C72B0")
            ax.set_xlabel("Revenue ($)")
        elif cfg["kind"] == "bar":
            ax.bar(data.index.astype(str), data.values, color="#4C72B0")
            ax.set_ylabel("Revenue ($)")
        elif cfg["kind"] == "line":
            ax.plot(data.index.astype(str), data.values,
                    marker="o", color="#4C72B0")
            ax.set_ylabel("Revenue ($)")
            plt.xticks(rotation=45)

        ax.set_title(cfg["title"], fontsize=14, fontweight="bold")
        plt.tight_layout()
        plt.savefig(cfg["file"], dpi=150)
        plt.close()
        print(f"Saved {cfg['file']}")

if __name__ == "__main__":
    df = load_file("sales_data.csv")
    df = clean_data(df)
    df = add_features(df)
    by_product, by_category, by_region, by_month = analyze(df)
    make_charts(by_product, by_region, by_month)