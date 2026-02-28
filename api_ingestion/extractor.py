from client import EcommerceAPIClient
from config import KEYWORD, LIMIT, MAX_PAGE
from logger import setup_logger

logger = setup_logger()

def extract_all():
    client = EcommerceAPIClient()
    all_items = []

    for page in range(1, MAX_PAGE + 1):
        data = client.fetch_page(KEYWORD, page, LIMIT)

        if not data or "items" not in data:
            logger.warning(f"No data at page {page}")
            break

        items = data["items"]
        all_items.extend(items)

        if not data.get("has_next", True):
            break

    logger.info(f"Total items fetched: {len(all_items)}")
    return all_items