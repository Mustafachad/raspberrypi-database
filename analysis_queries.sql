-- Which coin had the biggest 24h price change?
SELECT coin, price_change_24h, fetched_at
FROM crypto_prices
WHERE fetched_at = (SELECT MAX(fetched_at) FROM crypto_prices)
ORDER BY price_change_24h DESC;

-- Average price and data points per coin
SELECT coin, ROUND(AVG(price_usd), 2) AS avg_price, COUNT(*) AS data_points
FROM crypto_prices
GROUP BY coin
ORDER BY avg_price DESC;

-- Pipeline run history
SELECT run_at, status, rows_inserted, error_message
FROM run_log
ORDER BY run_at DESC;

-- Hourly price change comparison
SELECT coin, price_usd, ROUND(price_change_1h, 4) AS change_1h_pct
FROM crypto_prices
WHERE fetched_at = (SELECT MAX(fetched_at) FROM crypto_prices)
ORDER BY price_change_1h DESC;
