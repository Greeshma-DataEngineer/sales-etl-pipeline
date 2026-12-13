# Sales Data ETL Pipeline Using Python and MySQL

## Project Overview

This project implements a basic ETL (Extract, Transform, Load) pipeline using Python and MySQL.

The pipeline extracts sales data from a CSV file, cleans and transforms the records using Python, and loads the processed data into a MySQL database for further analysis.

The main objective of this project is to understand the fundamentals of data engineering, including data extraction, data transformation, database connectivity, data loading, and SQL analysis.

## Technologies Used

- **Python** – Data extraction, cleaning, and transformation
- **MySQL** – Data storage and SQL analysis
- **MySQL Connector/Python** – Python-to-MySQL connectivity
- **CSV** – Source data format
- **Git and GitHub** – Version control and project hosting

## Project Architecture

```text
             Sales CSV File
                   |
                   v
             Extract (Python)
                   |
                   v
           Transform (Python)
                   |
          Data Cleaning and
             Validation
                   |
                   v
             Load (Python)
                   |
                   v
             MySQL Database
                   |
                   v
              SQL Analysis
```

## Project Structure

```text
sales-etl-pipeline/
│
├── data/
│   └── sales_data.csv
│
├── python/
│   ├── __init__.py
│   ├── extract.py
│   ├── transform.py
│   └── load.py
│
├── sql/
│   ├── create_tables.sql
│   └── analysis.sql
│
├── main.py
├── .gitignore
├── README.md
└── requirements.txt
```

## ETL Process

### 1. Extract

- Reads sales records from a CSV file.
- Uses Python's `csv` module.
- Loads records using `csv.DictReader()`.

### 2. Transform

- Removes records with blank customer names.
- Validates positive quantity and price values.
- Removes duplicate order IDs.
- Standardizes customer, city, and product names.
- Converts quantity and price into numeric data types.
- Converts order dates into MySQL-compatible date format.
- Calculates total sales amount for each order.

**Formula:**

```text
Total Amount = Quantity × Price
```

### 3. Load

- Connects Python to MySQL using `mysql-connector-python`.
- Inserts cleaned records into the `cleaned_sales` table.
- Uses parameterized SQL queries.
- Uses `executemany()` for batch insertion.
- Uses `commit()` to save the inserted records.

## Database Schema

**Database:** `sales_db`

**Table:** `cleaned_sales`

| Column       | Data Type       |
|--------------|-----------------|
| order_id     | INT PRIMARY KEY |
| customer     | VARCHAR(100)    |
| city         | VARCHAR(100)    |
| product      | VARCHAR(100)    |
| quantity     | INT             |
| price        | DECIMAL(10,2)   |
| order_date   | DATE            |
| total_amount | DECIMAL(12,2)   |

## SQL Analysis

The project includes SQL queries to perform basic sales analysis:

- Calculate total revenue.
- Calculate city-wise revenue.
- Calculate product-wise quantity sold.

Example:

```sql
SELECT SUM(total_amount) AS total_revenue
FROM cleaned_sales;
```

## Setup and Execution

### Prerequisites

- Python 3.x
- MySQL Server
- MySQL Workbench
- Git

### Step 1: Clone the repository

```bash
git clone https://github.com/Greeshma-DataEngineer/sales-etl-pipeline.git
```

### Step 2: Navigate to the project folder

```bash
cd sales-etl-pipeline
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Create the MySQL database

Execute the SQL script in MySQL Workbench:

```sql
CREATE DATABASE sales_db;
```

Then execute the table creation script from `sql/create_tables.sql`.

### Step 5: Configure database credentials

Create a `.env` file in the project root:

```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=sales_db
```

Do not upload `.env` to GitHub. It is excluded through `.gitignore`.

### Step 6: Run the ETL pipeline

```bash
python main.py
```

The pipeline reads the CSV file, transforms the records, and loads them into MySQL.

## Key Learning Outcomes

Through this project, I gained practical experience with:

- Python functions, loops, lists, and dictionaries.
- CSV data extraction.
- Data cleaning and validation.
- Data type conversion and date formatting.
- Duplicate record handling during transformation.
- Python and MySQL connectivity.
- SQL table creation and data insertion.
- SQL aggregation using `SUM()` and `GROUP BY`.
- Git version control and GitHub.

## Future Improvements

- Implement UPSERT to handle repeated pipeline executions.
- Add logging and exception handling.
- Improve data validation.
- Add incremental data loading.
- Expand SQL analysis with joins and window functions.

## Author

**Greeshma**

GitHub: [Greeshma-DataEngineer](https://github.com/Greeshma-DataEngineer)

Project Repository: [Sales ETL Pipeline](https://github.com/Greeshma-DataEngineer/sales-etl-pipeline)
