import requests
import os
from dotenv import load_dotenv
import argparse
from requests.exceptions import HTTPError


def get_exchange_rates(api_key, base_currency):
    url = f"https://v6.exchangerate-api.com/v6/{api_key}/latest/{base_currency}"
    response = requests.get(url)
    response.raise_for_status()
    return response.json()["conversion_rates"]


def convert_amount(conversion_rates, target_currency, amount):
    converted = amount * conversion_rates[target_currency]
    print(f"курс конветанции: {conversion_rates[target_currency]}")
    return converted


def main():
    load_dotenv()
    api_key = os.getenv("API_KEY")
    parser = argparse.ArgumentParser(description="Конвентирует курс валюты в другой, и помогае узнать другие курсы валют.")
    parser.add_argument("-b", "--base", help="Укажите базовую валюту(например, RUB)", default="RUB")
    parser.add_argument("-t", "--target", help="Укажите целевую валюту(например, USD)", default="USD")
    parser.add_argument("-a", "--amount", help="Укажите сумму для конвертации", type=float, default="10000")
    args = parser.parse_args()
    try:
        conversion_rates = get_exchange_rates(api_key, args.base)
        print(f"Конвертированная сумма: {convert_amount(conversion_rates, args.target, args.amount)} {args.target}")
    except HTTPError as http_err:
        print("Произошла ошибка на серввере, пробуйте позже!")


if __name__ == '__main__':
    main()