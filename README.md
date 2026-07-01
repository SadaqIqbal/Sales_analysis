# Sales Data Analysis

An analysis of 420 sales records from 2025, exploring what drives revenue across a product catalog — which products and regions carry the business, and whether there's any seasonal pattern.

## The question

> What drives revenue across this product catalog — which products and regions carry it, and is there a seasonal pattern over 2025?

## Data

A dataset of 420 individual sales records, each with:

- `date` — date of sale
- `product` — item sold
- `category` — product category
- `quantity` — units sold
- `unit_price` — price per unit
- `region` — sales region (North, South, East, West)

A `revenue` column (`quantity × unit_price`) was derived for the analysis.

## Approach

The analysis runs as a clear pipeline:

1. **Load** the data
2. **Clean & validate** — parse dates, check for missing values and duplicates
3. **Derive features** — compute revenue and a month column
4. **Analyze** — group revenue by product, category, region, and month
5. **Visualize** — save charts for the key findings

The dataset was checked for missing values (none found) before analysis.

## Findings

**1. Revenue is concentrated in a few high-value products.**
The Standing Desk and Office Chair alone account for roughly 52% of total revenue. The biggest earners are expensive items, not the most frequently sold ones — low-cost high-volume products like USB cables and sticky notes contribute very little to revenue despite likely selling in large quantities.

**2. Furniture and Electronics drive the business.**
These two categories make up around 91% of total revenue. Accessories, Home Office, and Stationery are minor contributors by comparison.

**3. West and East lead regionally; South lags.**
West and East are effectively tied for the top spot, while South trails the leading regions by roughly 35%. This points to a regional gap worth investigating further.

**4. No clear seasonal pattern.**
Monthly revenue fluctuates within a normal range across the year with no consistent upward or downward trend. There is no evidence of seasonality in this dataset.

## Charts

- `revenue_by_product.png` — revenue by product
- `revenue_by_region.png` — revenue by region
- `revenue_by_month.png` — monthly revenue trend

## How to run

```bash
pip install pandas matplotlib
python analysis.py
```

The script prints the summary tables and saves the three charts as PNG files.

## Tools

Python, pandas, matplotlib.
