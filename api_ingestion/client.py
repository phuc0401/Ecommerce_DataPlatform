import requests
from config import BASE_URL, REQUEST_TIMEOUT, SLEEP_TIME, MAX_RETRY
from rate_limiter import rate_limit
from logger import setup_logger

logger = setup_logger()

class EcommerceAPIClient:

    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": "Mozilla/5.0"
        })

    def fetch_page(self, keyword, page, limit):
        params = {
            "keyword": keyword,
            "page": page,
            "limit": limit
        }

        for attempt in range(MAX_RETRY):
            try:
                response = self.session.get(
                    BASE_URL,
                    params=params,
                    timeout=REQUEST_TIMEOUT
                )
                response.raise_for_status()
                rate_limit(SLEEP_TIME)
                logger.info(f"Fetched page {page}")
                return response.json()

            except requests.exceptions.RequestException as e:
                logger.error(f"Attempt {attempt+1} failed at page {page}: {e}")

        logger.error(f"Failed after {MAX_RETRY} retries at page {page}")
        return None