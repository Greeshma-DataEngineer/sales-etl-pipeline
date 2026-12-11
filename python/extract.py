import csv

def extract_sales_data(file_path):

    sales = []

    with open(file_path, "r") as file:

        reader = csv.DictReader(file)

        for row in reader:
            sales.append(row)

    return sales


sales_data = extract_sales_data("data/sales_data.csv")

print(sales_data)
print("Total records:", len(sales_data))