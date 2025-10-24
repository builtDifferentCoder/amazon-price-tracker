import os

from bs4 import BeautifulSoup
import requests
import sib_api_v3_sdk
from sib_api_v3_sdk.rest import ApiException
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("BREVO_API_KEY")
configuration = sib_api_v3_sdk.Configuration()
configuration.api_key[
    'Authorization'] = "xkeysib83c34ad6b980692c25612d16cecae08180842f36230d95197027b9a41961193e-ObRa9hN7ffG70XnN"
api_instance = sib_api_v3_sdk.TransactionalEmailsApi(
    sib_api_v3_sdk.ApiClient(configuration))

headers = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/141.0.0.0 Safari/537.36"
    ),
    "Accept": (
        "text/html,application/xhtml+xml,application/xml;"
        "q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8"
    ),
    "Accept-Encoding": "gzip, deflate, br, zstd",
    "Accept-Language": "en-US,en;q=0.9",
    "Cache-Control": "no-cache",
    "Pragma": "no-cache",
    "DNT": "1",
    "Upgrade-Insecure-Requests": "1",
    "Connection": "keep-alive",
    "Sec-Fetch-Dest": "document",
    "Sec-Fetch-Mode": "navigate",
    "Sec-Fetch-Site": "none",
    "Sec-Fetch-User": "?1",
    "Priority": "u=0, i",
    # Optional cookie or referer helps even more:
    "Referer": "https://www.ebay.com/",
}

url = "https://www.ebay.com/itm/256942721121"
response = requests.get(url, headers=headers)
html = response.text

soup = BeautifulSoup(html, 'lxml')
div = soup.find('div', class_='x-price-primary')
span = div.find('span').text
split = span.split(' ')[1][1:]
price = float(split)

if price < 300.0:
    send_mail = sib_api_v3_sdk.SendSmtpEmail(
        to=[{"email": "ch.hamzagorya.794@gmail.com", "name": "Mr ace"}],
        sender={"email": "acecoder794@gmail.com",
                "name": "Hamza"},
        subject="🔥 Price Drop Alert!",
        html_content=f"<h3>Good news!</h3><p>Your tracked product’s price "
                     f"dropped. Check it now! The current price is {price}</p>"
    )
    try:
        res = api_instance.send_transac_email(send_mail)
        print(res)
    except ApiException as e:
        print(e)
