from alpaca.trading.client import TradingClient # Connects to trading account
from alpaca.data.historical import CryptoHistoricalDataClient # Connects to market data
from alpaca.data.requests import CryptoLatestQuoteRequest # Formats the data request

class boat: # Main bot template
    
    def __init__(self, api, secret): # Initializes bot with credentials
        self.api = api
        self.secret = secret
        self.client = TradingClient(api, secret, paper=True) # Paper trading connection
        self.inspector = CryptoHistoricalDataClient(api, secret) # Market data connection

    def get_price(self, symbol): # Function to fetch current price
        request_form = CryptoLatestQuoteRequest(symbol_or_symbols=symbol) # Prepares the request
        market_data = self.inspector.get_crypto_latest_quote(request_form) # Fetches the data
        print(market_data) # Displays the raw datae(request_form) # Fetches the data
        print(market_data) # Displays the raw data