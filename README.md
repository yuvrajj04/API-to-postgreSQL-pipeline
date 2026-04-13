# 🚀 ETL Pipeline (Python + PostgreSQL)

## 📌 Overview

This project implements an end-to-end ETL (Extract, Transform, Load) pipeline using Python and PostgreSQL.

## ⚙️ Features

* Extracts data from REST API
* Transforms nested JSON into structured format
* Loads data into PostgreSQL
* Implements staging layer (raw + cleaned tables)
* Supports incremental data loading
* Uses environment variables for secure credential management

## 🧱 Architecture

API → Raw Table → Transform → Clean Table

## 🛠️ Tech Stack

* Python
* PostgreSQL
* REST API
* psycopg2
* python-dotenv

## ▶️ How to Run

1. Clone the repo
2. Create `.env` file
3. Install dependencies:

   ```
   pip install -r requirements.txt
   ```
4. Run:

   ```
   python main.py
   ```

## 📈 Future Improvements

* Dockerization
* Airflow orchestration
* Cloud deployment
