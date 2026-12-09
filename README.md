# Sales Data Analysis

Analysis of a sales dataset using Python, Pandas, NumPy and Matplotlib in Google Colab.

## Objectives
- Import and clean sales data (handle missing values, remove duplicates)
- Analyze monthly sales trends
- Find top-selling products
- Compare sales by city
- Visualize results with Matplotlib

## Tools Used
Python, Google Colab, Pandas, NumPy, Matplotlib

## Files
- `sales_analysis_colab.py` : full analysis code
- `sales_data.csv` : sales dataset (600 orders, 2025)
- `monthly_sales.png`, `top_products.png`, `sales_by_city.png` : charts

## How to Run
1. Open Google Colab and create a new notebook.
2. Paste the code from `sales_analysis_colab.py` into a cell.
3. Run the cell and upload `sales_data.csv` when asked.
4. The insights are printed and charts are saved in the `charts/` folder.

## Key Insights
- Total revenue: 16,624,200
- Best month: March 2025 (2,301,800)
- Worst month: April 2025 (853,400)
- Top product by units: Headphones (312 units)
- Top city by revenue: Mumbai (4,120,400)

## Charts
### Monthly Sales
![Monthly Sales](monthly_sales.png)

### Top-Selling Products
![Top Products](top_products.png)

### Sales by City
![Sales by City](sales_by_city.png)

## Data Cleaning Steps
- Removed duplicate rows
- Converted date, quantity and price to correct types
- Filled missing quantity with the median and missing price with the product's median price
- Dropped rows with missing city or product
- Added `revenue` and `month` columns
