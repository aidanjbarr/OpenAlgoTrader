# OpenAlgoTrader

A modular, extensible trading research platform for strategy development, backtesting, and live trading.

## Features

- Plug-in trading strategies (Python)
- Backtest engine with simulated exchange
- Connect to real or paper trading APIs
- Mathematical model integration (e.g., cointegration, Kalman filter)
- Web dashboard for analytics and control

## Quick Start

```bash
git clone ...
cd openalgotrader
pip install -r requirements.txt
python cli.py --strategy mean_reversion --data BTCUSD.csv
