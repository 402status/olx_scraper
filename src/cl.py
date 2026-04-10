from typing import *
import requests

class CurrencyLayer:
  def __init__(self, token: str):
    self.__token = token

  def get_rates(self, currency: str) -> Dict[str, float]:
    response = requests.get(f"http://api.currencylayer.com/live?access_key={self.__token}&source={currency}")
    response.raise_for_status()

    dict = response.json()
    rates = { key[len(currency):]: dict["quotes"][key] for key in dict["quotes"] }

    return rates