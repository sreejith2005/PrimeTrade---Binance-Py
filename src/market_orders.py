import sys
import logging
from binance.client import Client
import os

# Setup logging
logging.basicConfig(filename='../bot.log', level=logging.INFO, format='%(asctime)s %(levelname)s %(message)s')

def validate_inputs(symbol: str, side: str, quantity: float) -> bool:
    # Basic checks (extend as needed)
    if side not in ['BUY', 'SELL']:
        logging.error(f'Invalid side: {side}')
        return False
    try:
        float(quantity)
    except ValueError:
        logging.error(f'Invalid quantity: {quantity}')
        return False
    return True

def place_market_order(symbol, side, quantity):
    api_key = os.getenv('BINANCE_API_KEY')
    api_secret = os.getenv('BINANCE_API_SECRET')
    client = Client(api_key, api_secret, testnet=True)  # Remove testnet for production

    try:
        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type='MARKET',
            quantity=quantity
        )
        logging.info(f'Market Order - {side} {quantity} {symbol}: {order}')
        print(order)
    except Exception as e:
        logging.error(f'Error placing market order: {e}')
        print("Order failed:", e)

if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Usage: python market_orders.py SYMBOL BUY/SELL QTY")
        sys.exit(1)
    symbol = sys.argv[1]
    side = sys.argv[2]
    quantity = float(sys.argv[3])
    if validate_inputs(symbol, side, quantity):
        place_market_order(symbol, side, quantity)
    else:
        print("Invalid input. Check bot.log for details.")
