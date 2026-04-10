from cl import *

class CConvertor:
  def __init__(self, to: str, rates: Dict[str, float]):
    self.__to = to
    self.__rates = rates

  def convert(self, base: str, amount: float) -> float:
    if base == self.__to:
      return amount
    try:
      return amount / float(self.__rates[base])
    except KeyError:
      raise KeyError(f"no '{base}' currency in rates")