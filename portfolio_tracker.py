# Hardcoded stock prices
STOCK_PRICES = {
    "AAPL": 180.0,
    "TSLA": 250.0,
    "GOOGL": 140.0,
    "MSFT": 320.0,
    "AMZN": 145.0
}

def display_available_stocks():
    """Displays the list of available stocks and their current prices."""
    print("\n--- Available Stocks ---")
    print(f"{'Ticker':<10} {'Price ($)':<10}")
    print("-" * 25)
    for ticker, price in STOCK_PRICES.items():
        print(f"{ticker:<10} {price:<10.2f}")
    print("-" * 25)

def get_stock_input():
    """Prompts the user for a stock ticker and quantity, with validation."""
    while True:
        ticker = input("\nEnter stock ticker (e.g., AAPL): ").upper().strip()
        
        # Validate stock ticker
        if ticker not in STOCK_PRICES:
            print("Error: Invalid stock ticker. Please choose from the available stocks.")
            continue
        
        # Validate quantity
        while True:
            qty_str = input(f"Enter quantity for {ticker}: ").strip()
            try:
                quantity = int(qty_str)
                if quantity <= 0:
                    print("Error: Quantity must be a positive integer.")
                    continue
                break  # Valid quantity entered
            except ValueError:
                print("Error: Please enter a valid integer for quantity.")
                
        return ticker, quantity

def display_summary(portfolio):
    """Calculates total values and prints a formatted summary table."""
    print("\n" + "="*55)
    print(" "*18 + "PORTFOLIO SUMMARY")
    print("="*55)
    print(f"{'Stock':<10} | {'Quantity':<10} | {'Price':<10} | {'Total Value':<15}")
    print("-" * 55)
    
    total_portfolio_value = 0.0
    
    for ticker, quantity in portfolio.items():
        price = STOCK_PRICES[ticker]
        total_value = price * quantity
        total_portfolio_value += total_value
        print(f"{ticker:<10} | {quantity:<10} | ${price:<9.2f} | ${total_value:<14.2f}")
        
    print("-" * 55)
    print(f"{'GRAND TOTAL':<36} ${total_portfolio_value:.2f}")
    print("="*55)
    
    return total_portfolio_value

def save_summary_to_file(portfolio, total_value):
    """Saves the formatted portfolio summary to a text file."""
    filename = "portfolio_summary.txt"
    try:
        with open(filename, 'w') as file:
            file.write("="*55 + "\n")
            file.write(" "*18 + "PORTFOLIO SUMMARY\n")
            file.write("="*55 + "\n")
            file.write(f"{'Stock':<10} | {'Quantity':<10} | {'Price':<10} | {'Total Value':<15}\n")
            file.write("-" * 55 + "\n")
            
            for ticker, quantity in portfolio.items():
                price = STOCK_PRICES[ticker]
                value = price * quantity
                file.write(f"{ticker:<10} | {quantity:<10} | ${price:<9.2f} | ${value:<14.2f}\n")
                
            file.write("-" * 55 + "\n")
            file.write(f"{'GRAND TOTAL':<36} ${total_value:.2f}\n")
            file.write("="*55 + "\n")
            
        print(f"\nSuccess: Portfolio summary saved to '{filename}'.")
    except Exception as e:
        print(f"\nError: Could not save to file. Details: {e}")

def main():
    print("Welcome to the Stock Portfolio Tracker!")
    
    # Dictionary to store user's stocks -> {ticker: quantity}
    portfolio = {}
    
    while True:
        display_available_stocks()
        ticker, quantity = get_stock_input()
        
        # Update portfolio: add to existing quantity or create new entry
        if ticker in portfolio:
            portfolio[ticker] += quantity
            print(f"Added {quantity} more shares of {ticker} to your portfolio.")
        else:
            portfolio[ticker] = quantity
            print(f"Added {quantity} shares of {ticker} to your portfolio.")
            
        # Ask if the user wants to continue
        choice = input("\nDo you want to add another stock? (yes/no): ").lower().strip()
        if choice not in ['yes', 'y']:
            break
            
    # If the user added at least one stock, show the summary
    if portfolio:
        total_value = display_summary(portfolio)
        
        save_choice = input("\nWould you like to save this summary to a file? (yes/no): ").lower().strip()
        if save_choice in ['yes', 'y']:
            save_summary_to_file(portfolio, total_value)
            
    print("\nThank you for using the Stock Portfolio Tracker!")

if __name__ == "__main__":
    main()
