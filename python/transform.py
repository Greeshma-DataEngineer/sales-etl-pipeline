
from datetime import datetime
#from extract import extract_sales_data

def transform_sales_data(sales_data):

    cleaned_sales = []

    for sale in sales_data:
        if not sale["customer"].strip():
            continue

        if int(sale["quantity"]) <= 0:
            continue

        if float(sale["price"]) <= 0:
            continue
        
        formatted_date = datetime.strptime(
        sale["order_date"], "%d-%m-%Y"
        ).strftime("%Y-%m-%d")

        cleaned_record = {
            "order_id": int(sale["order_id"]),
            "customer": sale["customer"].strip().title(),
            "city": sale["city"].strip().title(),
            "product": sale["product"].strip().title(),
            "quantity": int(sale["quantity"]),
            "price": float(sale["price"]),
            "order_date": formatted_date,
            "total_amount": int(sale["quantity"]) * float(sale["price"])
        }

        if any(existing["order_id"] == cleaned_record["order_id"] for existing in cleaned_sales):
            continue

        cleaned_sales.append(cleaned_record)

    return cleaned_sales

def calculate_total_revenue(cleaned_sales):
    total_revenue = 0
    for sale in cleaned_sales:
        total_revenue += sale["total_amount"]
    return total_revenue


def calculate_city_revenue(cleaned_sales):
    city_revenue = {}
    for sale in cleaned_sales:
        city = sale["city"]
        revenue = sale["total_amount"]
        if city in city_revenue:
            city_revenue[city] += revenue
        else:
            city_revenue[city] = revenue
    return city_revenue

#sales_data = extract_sales_data("data/sales_data.csv")
#cleaned_sales = transform_sales_data(sales_data)

#print(cleaned_sales)
#print("The total number of cleaned records:", len(cleaned_sales))
#print("Total revenue from cleaned sales data:", calculate_total_revenue(cleaned_sales))
#print("Revenue by city from cleaned sales data:", calculate_city_revenue(cleaned_sales))
#print("Cleaned records:", len(cleaned_sales))
#print("First cleaned record:", cleaned_sales[0])
#print("Order date of first record:", cleaned_sales[0]["order_date"])