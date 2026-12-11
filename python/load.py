
import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

def create_connection():

    connection = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

    return connection

def load_sales_data(cleaned_sales):

    connection = create_connection()
    cursor = connection.cursor()

    query = """
        INSERT INTO cleaned_sales
        (order_id, customer, city, product, quantity,
         price, order_date, total_amount)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """
    values_list = []
    for sale in cleaned_sales:
        values = (
            sale["order_id"],
            sale["customer"],
            sale["city"],
            sale["product"],
            sale["quantity"],
            sale["price"],
            sale["order_date"],
            sale["total_amount"]
        )
        values_list.append(values)

    cursor.executemany(query, values_list)
    connection.commit()

    print(cursor.rowcount, "records inserted successfully!")

    cursor.close()
    connection.close()

