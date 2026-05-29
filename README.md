# Amazon Product ETL Pipeline

## Overview

This project demonstrates an end-to-end ETL (Extract, Transform, Load) pipeline built using Python, Pandas, PostgreSQL, and SQLAlchemy.

The pipeline extracts Amazon product data from a CSV file, transforms and cleans the data, and loads it into PostgreSQL for analysis.

## Tech Stack

* Python
* Pandas
* PostgreSQL
* SQLAlchemy
* SQL

## Project Structure

amazon-etl-pipeline/

├── data/
│ └── amazon.csv
├── scripts/
│ ├── extract.py
│ ├── transform.py
│ ├── load.py
│ └── main.py
├── sql/
│ └── analysis_queries.sql
├── requirements.txt
├── .gitignore
└── README.md

## ETL Workflow

### Extract

* Read Amazon product dataset from CSV.

### Transform

* Clean price columns.
* Remove currency symbols.
* Convert columns into numeric data types.
* Handle missing values.

### Load

* Load transformed data into PostgreSQL.

## Analytics

* Total Products Analysis
* Average Product Rating
* Top Rated Products
* Category-wise Product Distribution
* Discount Analysis

## Skills Demonstrated

* ETL Pipeline Development
* Data Cleaning and Transformation
* PostgreSQL Integration
* SQL Analytics
* Python Automation

## Future Improvements

* Apache Airflow Integration
* Docker Containerization
* AWS S3 Storage
* Automated Scheduling

## Project Screenshots

### ETL Pipeline Success
![ETL Success](screenshots/etl_success.png)

### PostgreSQL Table
![PostgreSQL](screenshots/postgres_table.png)

### SQL Analytics Queries
![SQL Queries](screenshots/sql_queries.png)