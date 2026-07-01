from binance.client import Client
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

API_KEY = os.getenv("API_KEY")
API_SECRET = os.getenv("API_SECRET")

client = Client(
    api_key=API_KEY,
    api_secret=API_SECRET,
    testnet=True
)

# Demo/Testnet URL
client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

def get_client():
    return client