from offer import Offer
from typing import List
from marketplace import *
from currencyconvert import *
import re

def remove_wrapped_text(text: str) -> str:
  pattern = r"<.*?>"
  cleaned_text = re.sub(pattern, "\n", text)
  return cleaned_text

class OlxPL(MarketPlace):
  def search(self, query: str, converter: CConvertor) -> List[Offer]:
    response = requests.get(f"https://www.olx.pl/api/v1/offers/?offset=0&limit=50&query={query}&sort_by=relevance%3Adesc")
    response.raise_for_status()
    
    dict = response.json()
    offers = []
    for offer in dict["data"]:
      try:
        c_amount, c_sym = [(param["value"]["value"], param["value"]["currency"]) for param in offer["params"] if param["key"] == "price"][0]
      except IndexError:
        continue

      try:
        price = converter.convert(c_sym.upper(), c_amount)
      except KeyError:
        continue

      try:
        offer_c = Offer(
          offer["title"],
          remove_wrapped_text(offer["description"]),
          price,
          offer["url"],
          [photo["link"].split(";s=")[0] for photo in offer["photos"]][0]
        )
      except IndexError:
        offer_c = Offer(
          offer["title"],
          remove_wrapped_text(offer["description"]),
          price,
          offer["url"],
          UNBOUND_IMAGE
        )
      
      offers.append(offer_c)

    return offers
  
class OlxRO(MarketPlace):
  def search(self, query: str, converter: CConvertor) -> List[Offer]:
    response = requests.get(f"https://www.olx.ro/api/v1/offers/?offset=0&limit=50&query={query}&sort_by=relevance%3Adesc")
    response.raise_for_status()
    
    dict = response.json()
    offers = []
    for offer in dict["data"]:
      try:
        c_amount, c_sym = [(param["value"]["value"], param["value"]["currency"]) for param in offer["params"] if param["key"] == "price"][0]
      except IndexError:
        continue

      try:
        price = converter.convert(c_sym.upper(), c_amount)
      except KeyError:
        continue

      try:
        offer_c = Offer(
          offer["title"],
          remove_wrapped_text(offer["description"]),
          price,
          offer["url"],
          [photo["link"].split(";s=")[0] for photo in offer["photos"]][0]
        )
      except IndexError:
        offer_c = Offer(
          offer["title"],
          remove_wrapped_text(offer["description"]),
          price,
          offer["url"],
          UNBOUND_IMAGE
        )
      
      offers.append(offer_c)

    return offers

class OlxUA(MarketPlace):
  def search(self, query: str, converter: CConvertor) -> List[Offer]:
    response = requests.get(f"https://www.olx.ua/api/v1/offers/?offset=0&limit=50&query={query}&sort_by=relevance%3Adesc")
    response.raise_for_status()
    
    dict = response.json()
    offers = []
    for offer in dict["data"]:
      try:
        c_amount, c_sym = [(param["value"]["value"], param["value"]["currency"]) for param in offer["params"] if param["key"] == "price"][0]
      except IndexError:
        continue

      try:
        price = converter.convert(c_sym.upper(), c_amount)
      except KeyError:
        continue

      try:
        offer_c = Offer(
          offer["title"],
          remove_wrapped_text(offer["description"]),
          price,
          offer["url"],
          [photo["link"].split(";s=")[0] for photo in offer["photos"]][0]
        )
      except IndexError:
        offer_c = Offer(
          offer["title"],
          remove_wrapped_text(offer["description"]),
          price,
          offer["url"],
          UNBOUND_IMAGE
        )
      
      offers.append(offer_c)

    return offers