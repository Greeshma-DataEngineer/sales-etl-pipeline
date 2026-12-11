CREATE DATABASE sales_db;
USE sales_db;
CREATE TABLE cleaned_sales (
    order_id INT PRIMARY KEY,
    customer VARCHAR(100),
    city VARCHAR(100),
    product VARCHAR(100),
    quantity INT,
    price DECIMAL(10,2),
    order_date DATE,
    total_amount DECIMAL(12,2)
);
USE sales_db;
SHOW TABLES;
DESCRIBE cleaned_sales;
USE sales_db;
SELECT * FROM cleaned_sales;
SELECT COUNT(*) AS total_records
FROM cleaned_sales;