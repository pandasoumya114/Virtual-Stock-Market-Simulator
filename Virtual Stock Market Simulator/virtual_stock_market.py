import random
import time

# -----------------------------
# STOCK CLASS
# -----------------------------
class Stock:
    def __init__(self, symbol, price, trend='neutral'):
        self.symbol = symbol
        self.price = price
        self.trend = trend
        self.history = [price]

    def update_price(self):
        """Simulate price change based on random fluctuations and trend."""
        change_percent = random.uniform(-0.05, 0.05)  # ±5%

        # Adjust by trend (bullish/bearish)
        if self.trend == 'bullish':
            change_percent += random.uniform(0.00, 0.03)
        elif self.trend == 'bearish':
            change_percent -= random.uniform(0.00, 0.03)

        self.price *= (1 + change_percent)
        self.price = round(max(1, self.price), 2)
        self.history.append(self.price)


# -----------------------------
# MARKET CLASS
# -----------------------------
class Market:
    def __init__(self):
        # Initialize stocks
        self.stocks = {
            "AAPL": Stock("AAPL", 150, 'bullish'),
            "TSLA": Stock("TSLA", 200, 'neutral'),
            "AMZN": Stock("AMZN", 130, 'bearish'),
            "GOOG": Stock("GOOG", 2800, 'neutral')
        }

    def update_market(self):
        """Update prices of all stocks."""
        for stock in self.stocks.values():
            stock.update_price()

    def display_prices(self):
        print("\n=== MARKET PRICES ===")
        for symbol, stock in self.stocks.items():
            print(f"{symbol}: ${stock.price}")
        print("=====================\n")


# -----------------------------
# USER CLASS
# -----------------------------
class User:
    def __init__(self, name, balance=10000):
        self.name = name
        self.balance = balance
        self.portfolio = {}
        self.transactions = []

    def buy_stock(self, stock: Stock, quantity):
        """Buy a stock if sufficient balance."""
        cost = stock.price * quantity
        if cost > self.balance:
            print("❌ Not enough balance!")
            return
        self.balance -= cost
        self.portfolio[stock.symbol] = self.portfolio.get(stock.symbol, 0) + quantity
        self.transactions.append(f"Bought {quantity} {stock.symbol} @ ${stock.price}")
        print(f"✅ Bought {quantity} shares of {stock.symbol} at ${stock.price}")

    def sell_stock(self, stock: Stock, quantity):
        """Sell a stock if owned."""
        if self.portfolio.get(stock.symbol, 0) < quantity:
            print("❌ You don’t own that many shares!")
            return
        self.portfolio[stock.symbol] -= quantity
        revenue = stock.price * quantity
        self.balance += revenue
        self.transactions.append(f"Sold {quantity} {stock.symbol} @ ${stock.price}")
        print(f"✅ Sold {quantity} shares of {stock.symbol} at ${stock.price}")

    def show_portfolio(self, market):
        """Display portfolio and current value."""
        print(f"\n💼 {self.name}'s Portfolio")
        total_value = self.balance
        for symbol, qty in self.portfolio.items():
            current_price = market.stocks[symbol].price
            value = qty * current_price
            total_value += value
            print(f"{symbol}: {qty} shares @ ${current_price} = ${round(value, 2)}")
        print(f"Cash: ${round(self.balance, 2)}")
        print(f"Total Portfolio Value: ${round(total_value, 2)}\n")

    def show_transactions(self):
        """Show transaction history."""
        print("\n📜 Transaction History:")
        for t in self.transactions:
            print("-", t)
        print()


# -----------------------------
# SIMULATION LOOP
# -----------------------------
def main():
    market = Market()
    user = User("Student")

    print("📈 Welcome to the Virtual Stock Market Simulator!")
    print("Start trading and learn how markets move!\n")

    while True:
        market.display_prices()
        user.show_portfolio(market)

        print("Options: [B]uy | [S]ell | [N]ext Day | [H]istory | [Q]uit")
        choice = input("Enter choice: ").strip().upper()

        if choice == 'B':
            symbol = input("Enter stock symbol to buy: ").upper()
            qty = int(input("Enter quantity: "))
            if symbol in market.stocks:
                user.buy_stock(market.stocks[symbol], qty)
            else:
                print("❌ Invalid stock symbol.")
        elif choice == 'S':
            symbol = input("Enter stock symbol to sell: ").upper()
            qty = int(input("Enter quantity: "))
            if symbol in market.stocks:
                user.sell_stock(market.stocks[symbol], qty)
            else:
                print("❌ Invalid stock symbol.")
        elif choice == 'N':
            market.update_market()
            print("\n📊 Market updated for next day...\n")
        elif choice == 'H':
            user.show_transactions()
        elif choice == 'Q':
            print("\nThank you for using the Virtual Stock Market Simulator!")
            user.show_portfolio(market)
            break
        else:
            print("❌ Invalid choice. Try again.")

        time.sleep(1)


# -----------------------------
# RUN THE PROGRAM
# -----------------------------
if __name__ == "__main__":
    main()
