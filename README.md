# Binance Futures Testnet Trading Bot

## Overview
A Python CLI application that places MARKET and LIMIT orders on Binance Futures Testnet.

## Features
- Place MARKET orders
- Place LIMIT orders
- BUY and SELL support
- Command Line Interface (CLI)
- Input validation
- Logging
- Exception handling

## Project Structure

```
TRADING_BOT/
├── bot/
├── logs/
├── cli.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

```bash
pip install -r requirements.txt
```

## Configure Environment

Create a `.env` file with:

```env
API_KEY=YOUR_API_KEY
API_SECRET=YOUR_API_SECRET
BASE_URL=https://testnet.binancefuture.com
```

## Run

### Market Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Limit Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 50000
```

## Requirements

- Python 3.x
- Binance Futures Testnet account
- Testnet API Key & Secret