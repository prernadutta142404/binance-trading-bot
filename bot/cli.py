import argparse

from bot.orders import place_market_order, place_limit_order
from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price,
)


def main():
    parser = argparse.ArgumentParser(
        description="Binance Futures Trading Bot"
    )

    parser.add_argument("--symbol", required=True, help="Example: BTCUSDT")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", required=True, help="MARKET or LIMIT")
    parser.add_argument("--quantity", required=True, type=float)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    try:
        symbol = args.symbol.upper()
        side = validate_side(args.side)
        order_type = validate_order_type(args.type)
        quantity = validate_quantity(args.quantity)

        print("\n========== ORDER SUMMARY ==========")
        print(f"Symbol      : {symbol}")
        print(f"Side        : {side}")
        print(f"Order Type  : {order_type}")
        print(f"Quantity    : {quantity}")

        if order_type == "LIMIT":
            if args.price is None:
                raise ValueError("LIMIT order requires --price")

            price = validate_price(args.price)
            print(f"Price       : {price}")

            order = place_limit_order(
                symbol,
                side,
                quantity,
                price,
            )

        else:
            order = place_market_order(
                symbol,
                side,
                quantity,
            )

        print("\n✅ Order Placed Successfully!")
        print("Order ID :", order["orderId"])
        print("Status   :", order["status"])
        print("Executed :", order["executedQty"])

        if "avgPrice" in order:
            print("Avg Price:", order["avgPrice"])

    except Exception as e:
        print("\n❌ Error:", e)


if __name__ == "__main__":
    main()