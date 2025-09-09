# Binance Futures Order Bot

### Overview

CLI bot to trade Binance USDT-M Futures with robust logging, input validation, and modular order scripts.

### Folder Structure

- `src/market_orders.py` — Market order placement
- `src/limit_orders.py` — Limit order placement
- `src/advanced/oco.py` — OCO advanced order (template/stub)
- `src/advanced/twap.py` — TWAP advanced order (template/stub)
- `bot.log` — Write logs here

### Setup

1. `pip install python-binance`
2. Set up `.env` with your `BINANCE_API_KEY` and `BINANCE_API_SECRET`
3. Export keys as environment variables

### Usage

- Place a market order:
python src/market_orders.py BTCUSDT BUY 0.01

- Place a limit order:
python src/limit_orders.py BTCUSDT BUY 0.01 50000

- Advanced orders (implement logic in corresponding files).

### Notes

- All logs written to `bot.log`
- Demo uses Binance testnet for safety
