"""
currency_api.py
Fetches live exchange rates from a free public API and parses the JSON response.
"""

import requests

API_URL = "https://open.er-api.com/v6/latest/{base}"


def fetch_exchange_rates(base_currency="USD"):
    """
    Request live exchange rates for base_currency.

    Returns a dictionary such as {"EUR": 0.92, "JPY": 149.5, ...},
    or None if the request or parsing fails.
    """
    url = API_URL.format(base=base_currency.upper())
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()          # raise an error for 4xx/5xx codes
        data = response.json()               # parse JSON into a Python dict
    except requests.exceptions.ConnectionError:
        print("Error: could not connect. Check your internet connection.")
        return None
    except requests.exceptions.Timeout:
        print("Error: the request timed out. Try again later.")
        return None
    except requests.exceptions.RequestException as error:
        print(f"Error: request failed ({error}).")
        return None
    except ValueError:
        print("Error: the API returned invalid JSON.")
        return None

    # The API reports success with {"result": "success", "rates": {...}}
    if data.get("result") != "success" or "rates" not in data:
        print("Error: the API did not return valid rate data.")
        return None

    return data["rates"]


def convert_amount(amount, target_currency, rates):
    """
    Convert an amount using a rates dictionary.
    Returns the converted value, or None if the currency code is not found.
    """
    rate = rates.get(target_currency.upper())
    if rate is None:
        return None
    return round(amount * rate, 2)
