# Crypto Price Dashboard

A real-time cryptocurrency data pipeline built on a Raspberry Pi.

## What it does
- Fetches live prices for Bitcoin, Ethereum, Solana, Cardano, Dogecoin and Ripple every hour
- Stores data in a PostgreSQL database
- Visualizes price trends in a Grafana dashboard

## Tech Stack
- Raspberry Pi 3
- Python 3
- PostgreSQL 17
- Grafana
- CoinGecko API
- Cron for scheduling

## How it works
A Python script runs every hour via cron, fetches crypto prices from the CoinGecko API and stores them in PostgreSQL. Grafana connects to the database and displays the data as time series charts.
## Setup

This project requires a `.env` file in the project root with your database password:
DB_PASSWORD=your_password_here
This file is not committed to the repo (see `.gitignore`) for security reasons.