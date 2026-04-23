import requests, json, os
from datetime import datetime, timedelta

def fetch_energy_data():
    end_date = datetime.utcnow()
    start_date = end_date - timedelta(days=7)
    url = f"https://api.energyzero.nl/v1/energyprices?fromDate={start_date.date()}T00:00:00.000Z&tillDate={end_date.date()}T23:59:59.999Z&interval=4&usageType=1&inclBtw=false"
    data = requests.get(url).json()

    os.makedirs("/opt/airflow/data/raw", exist_ok=True)
    file_name = f"/opt/airflow/data/raw/energy_{end_date.strftime('%Y%m%d_%H%M%S')}.json"
    with open(file_name, "w") as f:
        json.dump(data, f)
    print(f"Saved: {file_name}")

fetch_energy_data()