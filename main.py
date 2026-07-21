import os
import requests
from bs4 import BeautifulSoup

headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

stranice = [
            { "site": "https://comel.hr/igraca-konzola-playstation-5-slim-digital-edition-e-chassis/", "element": ".price-currency" },
            { "site": "https://www.ekupi.hr/hr/elektronika/gaming/konzole/playstation-5-slim-digital-edition-e-chassis-fortnite-flowering-chaos-vch/p/EK000787788", "element": ".final-price" },
            { "site": "https://www.mikronis.hr/proizvod/sony-playstation-5-slim-digital-edition-e-chassis-fortnite-flowering-chaos-vch/52662", "element": ".price-now" }
]  

PRAG = 400
matching_prices = []



for stranica in stranice:
    try:
                    url = stranica["site"]
                    res = requests.get(url, headers=headers)
                    soup = BeautifulSoup(res.content, "html.parser")
                    price = float(soup.select_one(stranica["element"]).get_text().replace("\xa0", "").replace(".", "").replace(",", ".").replace("€", "").replace("s PDV-om", "").strip())
                    if price < PRAG:
                        matching_prices.append((stranica["site"], price))
                    print(f"Price from {stranica['site']}: {price}")
    except Exception as e:
        print(f"Error occurred while processing {stranica['site']}: {e}")

def send_message(matching_prices):
    webhook_url = os.getenv("WEBHOOK_URL")
    message = "Cijene ispod 400€:\n"
    for site, price in matching_prices:
        message += f"{site}: {price}€\n"
    payload = {"content": message}
    requests.post(webhook_url, json=payload)

if matching_prices:
    send_message(matching_prices)
    
    
    
    