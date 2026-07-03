import yfinance as yf

print("--- Stock Tracker ---")

ticker_input = input("Enter Stock Ticker (e.g., AAPL, TSLA): ").upper()
buy_price = float(input("Enter your Buy Price: $"))
quantity = float(input("Enter Quantity (number of shares): "))

print("\nFetching live price... Please wait...")

stock = yf.Ticker(ticker_input)
live_history = stock.history(period="1d")
live_price = round(live_history["Close"].iloc[-1], 2)

total_cost = quantity * buy_price
current_value = quantity * live_price
profit_or_loss = current_value - total_cost

print("-" * 35)
print(f"Stock Name:    {ticker_input}")
print(f"Live Price:    ${live_price}")
print(f"Total Cost:    ${total_cost}")
print(f"Current Value: ${current_value}")
print(f"Profit/Loss:   ${profit_or_loss}")
print("-" * 35)
