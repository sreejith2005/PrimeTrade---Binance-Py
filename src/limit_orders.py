import sys
import logging
from binance.client import Client
import os

logging.basicConfig(filename='../bot.log', level=logging.INFO, format='%(asctime)s %(levelname)s %(message)s')

def validate_inputs(symbol: str, side: str, quantity: float, price: float) -> bool:
    if side not in ['BUY', 'SELL']:
        logging.error(f'Invalid side: {side}')
        return False
    try:
        float(quantity)
        float(price)
    except ValueError:
        logging.error(f'Invalid quantity or price.')
        return False
    return True

def place_limit_order(symbol, side, quantity, price):
    api_key = os.getenv('BINANCE_API_KEY')
    api_secret = os.getenv('BINANCE_API_SECRET')
    client = Client(api_key, api_secret, testnet=True)

    try:
        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type='LIMIT',
            timeInForce='GTC',
            quantity=quantity,
            price=price
        )
        logging.info(f'Limit Order - {side} {quantity} {symbol} @ {price}: {order}')
        print(order)
    except Exception as e:
        logging.error(f'Error placing limit order: {e}')
        print("Order failed:", e)

if __name__ == "__main__":
    if len(sys.argv) != 5:
        print("Usage: python limit_orders.py SYMBOL BUY/SELL QTY PRICE")
        sys.exit(1)
    symbol = sys.argv[1]
    side = sys.argv[2]
    quantity = float(sys.argv[3])
    price = float(sys.argv[4])
    if validate_inputs(symbol, side, quantity, price):
        place_limit_order(symbol, side, quantity, price)
    else:
        print("Invalid input. Check bot.log for details.")
