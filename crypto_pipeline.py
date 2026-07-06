import os
import psycopg2
import requests
from dotenv import load_dotenv

load_dotenv()

def log_run(cur, conn, status, rows_inserted=0, error_message=None):
    cur.execute("""
        INSERT INTO run_log (status, rows_inserted, error_message)
        VALUES (%s, %s, %s)
    """, (status, rows_inserted, error_message))
    conn.commit()

def get_previous_price(cur, coin):
    cur.execute("""
        SELECT price_usd FROM crypto_prices
        WHERE coin = %s
        ORDER BY fetched_at DESC
        LIMIT 1
    """, (coin,))
    result = cur.fetchone()
    return result[0] if result else None

def main():
    conn = None
    cur = None
    try:
        conn = psycopg2.connect(
            host="localhost",
            database="mydb",
            user="mus",
            password=os.getenv("DB_PASSWORD")
        )
        cur = conn.cursor()

        url = "https://api.coingecko.com/api/v3/simple/price"
        params = {
            "ids": "bitcoin,ethereum,solana,cardano,dogecoin,ripple",
            "vs_currencies": "usd",
            "include_market_cap": "true",
            "include_24hr_vol": "true",
            "include_24hr_change": "true"
        }

        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()

        rows = 0
        for coin, values in data.items():
            prev_price = get_previous_price(cur, coin)
            current_price = values["usd"]

            if prev_price:
                price_change_1h = ((current_price - float(prev_price)) / float(prev_price)) * 100
            else:
                price_change_1h = None

            cur.execute("""
                INSERT INTO crypto_prices (coin, price_usd, market_cap, volume_24h, price_change_24h, price_change_1h)
                VALUES (%s, %s, %s, %s, %s, %s)
            """, (
                coin,
                current_price,
                values["usd_market_cap"],
                values["usd_24h_vol"],
                values["usd_24h_change"],
                price_change_1h
            ))
            rows += 1

        conn.commit()
        log_run(cur, conn, "success", rows)
        print(f"Data inserted successfully! {rows} rows added.")

    except requests.exceptions.RequestException as e:
        print(f"API error: {e}")
        if cur and conn:
            log_run(cur, conn, "failed", 0, str(e))

    except psycopg2.Error as e:
        print(f"Database error: {e}")

    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()

main()