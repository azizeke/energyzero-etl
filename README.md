# EnergyZero ETL Project

## 📌 About the Project

This project is an ETL pipeline that automatically fetches daily energy prices
from the EnergyZero API, transforms them using Pandas, and manages the workflow
with Apache Airflow.

## 🏗️ Project Structure

energyzero_etl/
├── dags/
│ └── energyzero_dag.py # Airflow DAG file
├── scripts/
│ ├── extract_energyzero.py # Fetch data from API
│ └── transform_pandas.py # Transform data
├── data/
│ ├── raw/ # Raw JSON files
│ └── processed/ # Processed Parquet files
├── docker-compose.yml # Docker services
├── requirements.txt # Python libraries
└── README.md # Project documentation

## 🚀 Setup

### Requirements

- Docker Desktop
- Python 3.8+

### Running the Project

```bash
# Start services
docker-compose up -d webserver scheduler postgres

# Go to Airflow UI
http://localhost:8082
```

### Login Credentials

- **Username:** admin
- **Password:** admin

## ⚙️ ETL Process

### 1. Extract

`extract_energyzero.py` — Fetches the last 7 days of energy prices from the EnergyZero API and saves them as JSON files in `data/raw/`.

### 2. Transform

`transform_pandas.py` — Processes the raw JSON data using Pandas:

- Splits date and time into separate columns
- Calculates 21% VAT (Price_with_VAT)
- Saves the result as Parquet format in `data/processed/`

### 3. Load

The processed Parquet file is ready for analysis and reporting.

## 📊 Outputs

| File           | Location        | Format  |
| -------------- | --------------- | ------- |
| Raw data       | data/raw/       | JSON    |
| Processed data | data/processed/ | Parquet |

## 🛠️ Technologies Used

- **Python** — Main programming language
- **Pandas** — Data processing
- **Apache Airflow** — Workflow management
- **Docker** — Container environment
- **PostgreSQL** — Airflow metadata database

## 📊 Power BI Dashboard

### Visualizations

The processed data is visualized in Power BI Desktop using the `energy_clean.csv` file.

### How to Open

1. Open Power BI Desktop
2. Click **Get Data → Text/CSV**
3. Select `data/processed/energy_clean.csv`
4. Click **Load**

### Charts Created

| Chart                      | Type       | X-axis     | Y-axis                |
| -------------------------- | ---------- | ---------- | --------------------- |
| Daily Energy Price Trend   | Line Chart | Date (Day) | Sum of price          |
| Daily Price with VAT Trend | Line Chart | Date (Day) | Sum of Price_with_VAT |
| Average Price              | Card       | -          | Average of price      |

### Key Insights

- Energy prices peaked on **April 18-19**
- Prices declined significantly after **April 20**
- VAT (21%) adds approximately **0.02 EUR** to the base price

### Dashboard Screenshot

![EnergyZero Dashboard](images/dashboard.png)

## 👤 Author

Aziz

# EnergyZero ETL Project

## 📌 Proje Hakkında

Bu proje, EnergyZero API'sinden günlük enerji fiyatlarını otomatik olarak çeken,
Pandas ile dönüştüren ve Apache Airflow ile yöneten bir ETL pipeline'ıdır.

## 🏗️ Proje Yapısı

energyzero_etl/
├── dags/
│ └── energyzero_dag.py # Airflow DAG dosyası
├── scripts/
│ ├── extract_energyzero.py # API'den veri çekme
│ └── transform_pandas.py # Veri dönüştürme
├── data/
│ ├── raw/ # Ham JSON verileri
│ └── processed/ # İşlenmiş Parquet verileri
├── docker-compose.yml # Docker servisleri
├── requirements.txt # Python kütüphaneleri
└── README.md # Proje dokümantasyonu

## 🚀 Kurulum

### Gereksinimler

- Docker Desktop
- Python 3.8+

### Çalıştırma

```bash
# Servisleri başlat
docker-compose up -d webserver scheduler postgres

# Airflow arayüzüne git
http://localhost:8082
```

### Giriş Bilgileri

- **Kullanıcı adı:** admin
- **Şifre:** admin

## ⚙️ ETL Süreci

### 1. Extract (Veri Çekme)

`extract_energyzero.py` — EnergyZero API'sinden son 7 günün enerji fiyatlarını çeker ve JSON formatında `data/raw/` klasörüne kaydeder.

### 2. Transform (Veri Dönüştürme)

`transform_pandas.py` — Ham JSON verisini Pandas ile işler:

- Tarih ve saat sütunlarını ayırır
- %21 KDV hesaplar (Price_with_VAT)
- Parquet formatında `data/processed/` klasörüne kaydeder

### 3. Load (Yükleme)

İşlenmiş Parquet dosyası analiz ve raporlama için hazırdır.

## 📊 Çıktılar

| Dosya         | Konum           | Format  |
| ------------- | --------------- | ------- |
| Ham veri      | data/raw/       | JSON    |
| İşlenmiş veri | data/processed/ | Parquet |

## 🛠️ Kullanılan Teknolojiler

- **Python** — Ana programlama dili
- **Pandas** — Veri işleme
- **Apache Airflow** — İş akışı yönetimi
- **Docker** — Container ortamı
- **PostgreSQL** — Airflow metadata veritabanı

## 👤 Yazar

Aziz
