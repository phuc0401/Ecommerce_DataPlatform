import json
import os
from datetime import datetime
from extractor import extract_all
from logger import setup_logger

logger = setup_logger()

def save_raw(data):
    os.makedirs("data/raw", exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"data/raw/products_{timestamp}.json"

    with open(filename, "w", encoding="utf-8") as f:
        json.dump({
            "crawl_time": timestamp,
            "total_records": len(data),
            "data": data
        }, f, ensure_ascii=False, indent=2)

    logger.info(f"Saved raw file: {filename}")

if __name__ == "__main__":
    logger.info("Starting ingestion...")
    data = extract_all()
    save_raw(data)
    logger.info("Ingestion completed.")