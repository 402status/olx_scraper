from offer import Offer
from typing import List
from marketplace import *
from currencyconvert import *

class Marktplaats(MarketPlace):
  def search(self, query: str, converter: CConvertor) -> List[Offer]:
    response = requests.get(f"https://www.marktplaats.nl/lrp/api/search?limit=100&offset=0&query={query}&searchInTitleAndDescription=true&viewOptions=list-view")
    response.raise_for_status()

    dict = response.json()
    
    offers = []
    for offer in dict["listings"]:
      match offer["priceInfo"]["priceType"]:
        case "FIXED":
          pass
        case _:
          continue

      price = converter.convert("EUR", offer["priceInfo"]["priceCents"]/100)
      try:
        offer_c = Offer(
          offer["title"],
          offer["description"],
          price,
          f"https://www.marktplaats.nl{offer['vipUrl']}",
          offer["pictures"][0]["largeUrl"]
        )
      except IndexError:
        offer_c = Offer(
          offer["title"],
          offer["description"],
          price,
          f"https://www.marktplaats.nl{offer['vipUrl']}",
          UNBOUND_IMAGE
        )
        
      offers.append(offer_c)

    return offers