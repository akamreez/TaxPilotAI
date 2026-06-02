import requests
import logging

logger = logging.getLogger(__name__)


def fetch_orders():

    try:

        response = requests.get(
            "https://jsonplaceholder.typicode.com/users"
        )

        if response.status_code != 200:
            logger.error(
                f"API failed with status {response.status_code}"
            )
            return []

        users = response.json()

        orders = []

        for user in users:

            orders.append(
                {
                    "state": "CA",
                    "amount": 50000
                }
            )

        return orders

    except Exception as e:

        logger.error(
            f"Failed to fetch orders: {e}"
        )

        return []