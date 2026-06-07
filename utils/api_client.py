# utils/api_client.py

import requests


def safe_get(url):

    try:

        response = requests.get(
            url,
            timeout=5
        )

        response.raise_for_status()

        return response.json()

    except Exception as e:

        return {

            "status": "ERROR",

            "message": str(e)
        }