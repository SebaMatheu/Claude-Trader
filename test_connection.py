import os
import sys
from dotenv import load_dotenv
from pybit.unified_trading import HTTP

load_dotenv()

API_KEY = os.getenv("BYBIT_API_KEY", "")
API_SECRET = os.getenv("BYBIT_API_SECRET", "")
TESTNET = os.getenv("BYBIT_TESTNET", "false").lower() == "true"


def test_connection():
    if not API_KEY or not API_SECRET:
        print("ERROR: BYBIT_API_KEY and BYBIT_API_SECRET must be set in .env")
        sys.exit(1)

    network = "testnet" if TESTNET else "mainnet"
    print(f"Connecting to Bybit {network}...")

    session = HTTP(
        testnet=TESTNET,
        api_key=API_KEY,
        api_secret=API_SECRET,
        recv_window=10000,
    )
    # Disable SSL verification to handle self-signed proxy certificates
    session.client.verify = False
    import urllib3
    urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

    # 1. Server time (no auth required)
    resp = session.get_server_time()
    server_time = resp["result"]["timeSecond"]
    print(f"  Server time : {server_time}")

    # 2. Account wallet balance
    resp = session.get_wallet_balance(accountType="UNIFIED")
    coins = resp["result"]["list"][0]["coin"]
    total_equity = resp["result"]["list"][0]["totalEquity"]
    print(f"  Account type: UNIFIED")
    print(f"  Total equity: {total_equity} USD")

    if coins:
        print("  Balances:")
        for coin in coins:
            if float(coin.get("walletBalance", 0)) > 0:
                print(f"    {coin['coin']}: {coin['walletBalance']} (equity: {coin['equity']})")

    print("\nConnection successful.")


if __name__ == "__main__":
    test_connection()
