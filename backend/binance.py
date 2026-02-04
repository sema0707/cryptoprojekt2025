import requests

SYMBOLS = {
    "BTC": "BTCEUR",
    "ETH": "ETHEUR",
    "BNB": "BNBEUR",
    "SOL": "SOLEUR",
    "XRP": "XRPEUR"
}

def get_prices():
    prices = {}
    for coin, symbol in SYMBOLS.items():
        r = requests.get("https://api.binance.com/api/v3/ticker/price", params={"symbol": symbol})
        data = r.json()
        prices[coin] = round(float(data["price"]), 2)
    return prices
