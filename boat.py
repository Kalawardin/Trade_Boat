from alpaca.trading.client import TradingClient # Connects to trading account
from alpaca.data.historical import CryptoHistoricalDataClient # Connects to market data
from alpaca.data.historical import StockHistoricalDataClient
from alpaca.data.requests import CryptoLatestQuoteRequest # Formats the data request
from alpaca.data.requests import StockLatestQuoteRequest

class boat: # Main bot template
    
    def __init__(self, api, secret): # Initializes bot with credentials
        self.api = api
        self.secret = secret
        self.client = TradingClient(api, secret, paper=True) # Paper trading connection
        
        # Data clients
        self.CrypInsp = CryptoHistoricalDataClient(api, secret)
        self.StckInsp = StockHistoricalDataClient(api,secret)
    
    def get_price(self, symbol): # Function to fetch current price
        
        if "/" in symbol:   
            request_crypto = CryptoLatestQuoteRequest(symbol_or_symbols=symbol) # Prepares the request
            market_crypto = self.CrypInsp.get_crypto_latest_quote(request_crypto) # Fetches the data
            result = market_crypto[symbol].ask_price
            
        else:
            request_stock = StockLatestQuoteRequest(symbol_or_symbols=symbol) # Prepares the request
            market_stock = self.StckInsp.get_stock_latest_quote(request_stock) # Fetches the data
            result = market_stock[symbol].ask_price
            
        return result
    
    def get_balance(self):
        account = self.client.get_account()
        cash_wallet = float(account.cash)
        total_balance = float(account.equity)
        equity_wallet = total_balance - cash_wallet
        
        return cash_wallet , total_balance , equity_wallet