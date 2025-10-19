# ✅ TASK 2: Stock Portfolio Tracker

# Hardcoded dictionary for stock prices
stock_prices = {
    "AAPL": 180,    # Apple
    "TSLA": 250,    # Tesla
    "GOOGL": 140,   # Google
    "AMZN": 130,    # Amazon
    "MSFT": 320     # Microsoft
}

def stock_portfolio_tracker():
    print("📈 Welcome to the Stock Portfolio Tracker!")
    print("Available Stocks and Prices:")
    for stock, price in stock_prices.items():
        print(f"  {stock} → ${price} per share")
    
    portfolio = {}  # to store user input
    total_value = 0

    while True:
        stock = input("\nEnter stock symbol (or 'done' to finish): ").upper()

        if stock == "DONE":
            break
        elif stock not in stock_prices:
            print("❌ Stock not found! Please enter a valid symbol from the list.")
            continue

        try:
            quantity = int(input(f"Enter quantity of {stock}: "))
        except ValueError:
            print("⚠️ Please enter a valid number for quantity.")
            continue

        portfolio[stock] = portfolio.get(stock, 0) + quantity
        total_value += stock_prices[stock] * quantity
        print(f"✅ Added {quantity} shares of {stock}.")

    # Summary
    print("\n📊 Portfolio Summary:")
    for stock, qty in portfolio.items():
        value = stock_prices[stock] * qty
        print(f"  {stock}: {qty} shares × ${stock_prices[stock]} = ${value}")

    print(f"\n💰 Total Investment Value: ${total_value}")

    # Option to save results
    save_option = input("\nWould you like to save the portfolio to a file? (yes/no): ").lower()
    if save_option == "yes":
        with open("portfolio_summary.txt", "w") as file:
            file.write("Stock Portfolio Summary\n")
            file.write("=======================\n")
            for stock, qty in portfolio.items():
                file.write(f"{stock}: {qty} shares × ${stock_prices[stock]} = ${stock_prices[stock] * qty}\n")
            file.write(f"\nTotal Investment Value: ${total_value}\n")
        print("📁 Portfolio saved to 'portfolio_summary.txt'.")

# Run the program
if __name__ == "__main__":
    stock_portfolio_tracker()