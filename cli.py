import argparse
from bot.orders import place_market_order, place_limit_order
from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price,
)


def main():
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")

    parser.add_argument("--symbol", required=True, help="Trading Symbol (e.g. BTCUSDT)")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", required=True, help="MARKET or LIMIT")
    parser.add_argument("--quantity", required=True, type=float)
    parser.add_argument("--price", type=float, help="Price (Required for LIMIT orders)")

    args = parser.parse_args()

    try:
        side = validate_side(args.side)
        order_type = validate_order_type(args.type)
        quantity = validate_quantity(args.quantity)

        print("\n========== ORDER REQUEST ==========")
        print(f"Symbol     : {args.symbol.upper()}")
        print(f"Side       : {side}")
        print(f"Order Type : {order_type}")
        print(f"Quantity   : {quantity}")

        if order_type == "LIMIT":
            if args.price is None:
                raise ValueError("Price is required for LIMIT orders.")

            price = validate_price(args.price)
            print(f"Price      : {price}")

            order = place_limit_order(
                args.symbol.upper(),
                side,
                quantity,
                price,
            )

        else:
            order = place_market_order(
                args.symbol.upper(),
                side,
                quantity,
            )

        print("\n========== ORDER RESPONSE ==========")
        print("Order ID      :", order.get("orderId"))
        print("Status        :", order.get("status"))
        print("Executed Qty  :", order.get("executedQty"))
        print("Average Price :", order.get("avgPrice", "N/A"))
        print("\n✅ Order placed successfully!")

    except Exception as e:
        print("\n❌ Error:", e)


if __name__ == "__main__":
    main()