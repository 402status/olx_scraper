class Offer:
  def __init__(self, title: str, description: str, price: float, url: str, image: str):
    self._price = price
    self._title = title
    self._description = description
    self._image = image
    self._url = url

  def __str__(self) -> str:
    return f"{self._title} - {self._url} ( {self._price}$ )"