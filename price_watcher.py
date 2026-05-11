import requests
from bs4 import BeautifulSoup
import asyncio
import telegram

TOKEN = "8535252410:AAEujDymNI3aMqHZtqKuIxbfWMBwEQmpuFk"
CHAT_ID = "5875763886"
SEUIL_PRIX = 60.0  # alerte si prix en dessous de ce montant

def get_prix():
    url = "https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")
    prix_text = soup.find("p", class_="price_color").text
    prix = float(prix_text.replace("Â£", "").replace("£", ""))
    return prix

async def envoyer_alerte(message):
    bot = telegram.Bot(token=TOKEN)
    await bot.send_message(chat_id=CHAT_ID, text=message)

async def main():
    prix = get_prix()
    print(f"Prix actuel : £{prix}")

    if prix < SEUIL_PRIX:
        await envoyer_alerte(f"🚨 Alerte prix ! Le livre est à £{prix} (seuil : £{SEUIL_PRIX})")
        print("Alerte envoyée !")
    else:
        print(f"Prix au dessus du seuil, pas d'alerte.")

asyncio.run(main())