# 📊 Ecommerce Data Platform

An end-to-end Data Engineering project that extracts data from an E-commerce API, processes it through ETL layers, and builds a Star Schema Data Warehouse for BI reporting.

> Developed as a Data Engineering portfolio project.

---

## 📌 Overview

This project simulates a modern data pipeline:
```bash
E-commerce API  
↓  
Python API Ingestion  
↓  
Raw JSON Storage  
↓  
MySQL (Raw Schema)  
↓  
Staging Layer  
↓  
Data Warehouse (Star Schema)  
↓  
BI Dashboard 
``` 

The system processes transactional e-commerce data including:

- Orders  
- Customers  
- Products  
- Payments  
- Sales metrics  

---

## 🚀 Features

- API extraction with pagination & rate limiting  
- Raw JSON storage for audit and reproducibility  
- MySQL raw data layer  
- Data cleaning and transformation (Staging)  
- Star Schema warehouse modeling  
- BI-ready dataset export  
- Logging for ingestion and ETL  

---

## 📁 Project Structure
```
Ecommerce_DataPlatform/
│
├── data/
│ ├── raw/
│ ├── staging/
│ └── warehouse/
│
├── api_ingestion/
│ ├── config.py
│ ├── client.py
│ ├── extractor.py
│ ├── rate_limiter.py
│ ├── logger.py
│ └── main.py
│
├── etl/
│ ├── load_raw_to_mysql.py
│ ├── transform_staging.py
│ ├── build_star_schema.py
│ └── incremental_load.py
│
├── sql/
│ ├── raw_schema.sql
│ ├── staging_schema.sql
│ └── star_schema.sql
│
├── logs/
│
├── outputs/
│
├── .env
├── requirements.txt
└── README.md

```

---

## ⭐ Data Warehouse Model (Star Schema)

### Dimension Tables

- dim_customer  
- dim_product  
- dim_date  
- dim_payment_method  

### Fact Table

- fact_sales  

The `fact_sales` table includes:

- order_id  
- customer_key  
- product_key  
- date_key  
- quantity  
- unit_price  
- total_amount  

---

## ⚙️ Installation & Usage

### 1️⃣ Clone Repository

```bash
git clone https://github.com/yourusername/Ecommerce_DataPlatform.git
cd Ecommerce_DataPlatform
```

### 2️⃣ Create Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate
```

### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 4️⃣ Configure Environment Variables
```bash
API_BASE_URL=https://api.example.com
API_KEY=your_api_key
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=ecommerce_dw
```

### 5️⃣ Run API Ingestion
```bash
python api_ingestion/main.py
```
Raw JSON files will be stored in:
```bash
data/raw/
```
### 6️⃣ Initialize Database
```bash
mysql -u root -p < sql/raw_schema.sql
mysql -u root -p < sql/staging_schema.sql
mysql -u root -p < sql/star_schema.sql
```

### 7️⃣ Run ETL Pipeline
```bash
python etl/load_raw_to_mysql.py
python etl/transform_staging.py
python etl/build_star_schema.py
```

### 8️⃣ Export BI Dataset
```bash
python etl/incremental_load.py
```

Outputs will be generated in:
```bash
outputs/
```

