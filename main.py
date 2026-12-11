from python.extract import extract_sales_data
from python.transform import transform_sales_data
from python.load import load_sales_data

sales_data = extract_sales_data("data/sales_data.csv")

print("Total records:", len(sales_data))

cleaned_sales = transform_sales_data(sales_data)

print("Cleaned records:", len(cleaned_sales))

load_sales_data(cleaned_sales)