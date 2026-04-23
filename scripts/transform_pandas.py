import pandas as pd
import glob, os, json

def transform_latest_json():
    os.makedirs("/opt/airflow/data/processed", exist_ok=True)
    latest_file = sorted(glob.glob("/opt/airflow/data/raw/*.json"))[-1]
    
    with open(latest_file, "r") as f:
        raw = json.load(f)
    
    df = pd.DataFrame(raw["Prices"])
    
    df["Date"] = pd.to_datetime(df["readingDate"]).dt.date
    df["Time"] = pd.to_datetime(df["readingDate"]).dt.time
    df["Price_with_VAT"] = df["price"] * 1.21

    output_file = "/opt/airflow/data/processed/energy_transformed.parquet"
    df.to_parquet(output_file, index=False)
    print(f"Saved: {output_file}")
    print(df.head())

transform_latest_json()