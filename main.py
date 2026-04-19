"""
Simple API Client

A Python script that:
1. Fetches data from a public API
2. Processes JSON output
3. Falls back to local sample data if the request fails
"""

from typing import Any, Dict

import requests


API_URL = "https://jsonplaceholder.typicode.com/todos/1"


def fetch_api_data() -> Dict[str, Any]:
    """Fetch data from a public API with fallback handling."""
    try:
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()
        data = response.json()
        data["source"] = "api"
        return data
    except requests.RequestException:
        return {
            "userId": 1,
            "id": 1,
            "title": "Fallback sample task",
            "completed": False,
            "source": "local_fallback",
        }


def format_output(data: Dict[str, Any]) -> str:
    """Format JSON data into a readable string."""
    return (
        f"Task ID: {data.get('id')}\n"
        f"User ID: {data.get('userId')}\n"
        f"Title: {data.get('title')}\n"
        f"Completed: {data.get('completed')}\n"
        f"Source: {data.get('source')}"
    )


if __name__ == "__main__":
    data = fetch_api_data()
    print("API Client Output:")
    print(format_output(data))
