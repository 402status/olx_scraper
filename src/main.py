from marktplaats import *
from olx import *

from telebot import *
from loadenv import *

cl = CurrencyLayer(cl_token)
marketplaces = [Marktplaats(), OlxPL(), OlxRO(), OlxUA()]

best_button = "💵 Best!"
results_amount_button = "🔢 Set results amount!"

bot = TeleBot(tg_token)

RESULTS = 5

@bot.message_handler(commands=["start"])
def start(message: types.Message):
  markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
  
  best = types.KeyboardButton(best_button)
  results_amount = types.KeyboardButton(results_amount_button)

  markup.add(best, results_amount)

  bot.reply_to(message, f"Hello, @{message.from_user.username}", reply_markup=markup)

@bot.message_handler(content_types=["text"])
def buttons_handle(message: types.Message):
  if message.text == best_button:
    bot.register_next_step_handler(bot.reply_to(message, "Please enter the query to search."), listen_query_step)
  elif message.text == results_amount_button:
    msg = bot.reply_to(message, f"Please enter results amount (previous value is {RESULTS})")
    bot.register_next_step_handler(msg, listen_results_amount_step)

def listen_query_step(message: types.Message):
  query = message.text

  cl = CurrencyLayer(cl_token)
  try:
    converter = CConvertor("USD", cl.get_rates("USD"))
  except:
    bot.reply_to(message, "Currency API failed, too many requests, try again later❌.")
    return

  offers = []
  for marketplace in marketplaces:
    offers += marketplace.search(query, converter)
  
  sorted = sort_most_profitable(offers)
  send_offers(message.chat.id, sorted[:min(len(sorted), RESULTS)])

def listen_results_amount_step(message: types.Message):
  global RESULTS
  try:
    RESULTS = int(message.text)

    bot.reply_to(message, f"Done! Current results amount is set to {RESULTS} ✅")
  except ValueError:
    msg = bot.reply_to(message, f"Cannot convert '{message.text}' to int, try again (previous value is {RESULTS}) ❌")
    bot.register_next_step_handler(msg, listen_results_amount_step)

def sort_most_profitable(offers: List[Offer]) -> List[Offer]:
  return sorted(offers, key=lambda offer: offer._price)

def send_offers(chat_id: int, offers: List[Offer]):
  for offer in offers:
    try:
      description = f"""
{offer._title}

{offer._description}
Price💵 - {"Free!" if offer._price == 0.0 else f'{offer._price}$'}
Link🌐 - {offer._url}
      """
      bot.send_photo(chat_id, offer._image, caption=description)
    except:
      try:
        description = f"""
{offer._title}

Price💵 - {"Free!" if offer._price == 0.0 else f'{offer._price}$'}
Link🌐 - {offer._url}
      """
        bot.send_photo(chat_id, offer._image, caption=description)
      except:
        continue

bot.polling(non_stop=True)