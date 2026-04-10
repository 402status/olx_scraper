from currencyconvert import CConvertor
from offer import Offer
from typing import *
from cl import *

UNBOUND_IMAGE = "https://picturesofmaidenhead.files.wordpress.com/2019/01/image-not-found.jpg?w=1620"

class MarketPlace:
  def search(self, query: str, converter: CConvertor) -> List[Offer]:
    raise NotImplementedError("This is an abstract class")