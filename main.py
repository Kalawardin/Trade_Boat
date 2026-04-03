from boat import boat as bt

api_key = input("Enter your alpaca key: ")
secret_key = input("Enter your alpaca secret key: ")

assault_boat = bt(api_key,secret_key)
assault_boat.get_price(input("Enter symbol of the asset: "))

