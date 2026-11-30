



#This project is a simple stock wallet. Thats it. For the moment only lets you insert stocks and thats it. Then in the future will have KPIs and everything

stockDb = {}
#Esta base de datos de los stocks esta recopilada con ia no lo voy a escribir a mano, asi que quizas algun precio difiera
pricesDb = {
    # --- Tech & Semiconductores ---
    "AAPL": 150.0,
    "GOOGL": 2800.0,
    "TSLA": 700.0,
    "MSFT": 420.5,
    "AMZN": 185.0,
    "META": 510.2,
    "NVDA": 135.4,
    "AMD": 162.8,
    "INTC": 24.5,
    "NFLX": 680.0,
    "ORCL": 140.3,
    "CRM": 295.0,
    "ADBE": 540.6,
    "QCOM": 175.2,
    "AVGO": 168.9,
    "IBM": 192.4,
    "UBER": 72.5,
    "SPOT": 340.0,
    "PLTR": 38.2,
    "SHOP": 78.4,

    # --- Finanzas & Pagos ---
    "JPM": 210.5,
    "V": 275.0,
    "MA": 465.8,
    "BAC": 40.2,
    "GS": 490.0,
    "PYPL": 74.6,
    "SQ": 68.3,
    "COIN": 215.0,

    # --- Consumo, Retail & Entretenimiento ---
    "WMT": 78.9,
    "COST": 890.0,
    "KO": 69.5,
    "PEP": 172.0,
    "MCD": 288.4,
    "SBUX": 94.2,
    "NKE": 82.5,
    "DIS": 92.8,
    "HD": 375.0,
    "PG": 168.4,

    # --- Salud & Farma ---
    "JNJ": 162.0,
    "PFE": 29.4,
    "LLY": 910.0,
    "UNH": 585.0,
    "MRK": 115.6,

    # --- Energía & Industria ---
    "XOM": 118.2,
    "CVX": 148.5,
    "BA": 160.0,
    "CAT": 355.4,
    "LMT": 560.0,

    # --- ETFs & Índices ---
    "SPY": 560.0,
    "QQQ": 480.5,
    "VOO": 515.2,
    "DIA": 412.0,
    "IWM": 220.4,
    "VTI": 278.0,

    # --- Criptomonedas (Major & Altcoins) ---
    "BTC": 64500.0,
    "ETH": 2650.0,
    "SOL": 148.5,
    "BNB": 590.0,
    "XRP": 0.58,
    "ADA": 0.36,
    "AVAX": 27.4,
    "DOGE": 0.11,
    "DOT": 4.45,
    "LINK": 11.8,
    "MATIC": 0.42,
    "LTC": 66.5,
    "UNI": 6.9,
    "ATOM": 4.8,
    "NEAR": 4.6,
    "ARB": 0.59,
    "OP": 1.65,
    "SUI": 1.55,
    "PEPE": 0.0000095,
    "SHIB": 0.000015,
    "USDT": 1.0,
    "USDC": 1.0,
}

def insert_stock():
    stock_name = input("Enter the stock name: ")
    stock_name = str(stock_name)
    stock_quantity = input("Enter the quantity of stocks: ")
    stock_quantity = int(stock_quantity)

    if(stock_quantity != None and stock_name in pricesDb):
        stockDb[stock_name] = stock_quantity
    elif(stock_quantity == None):
        print("Quantity cannot be null. Please try again.")
    elif(stock_name not in pricesDb):
        print("Stock name not found in the price database. Please try again.")
    
    

def view_stocks():
    # Here you can add functionality to view the stocks in the wallet
    for stock_name, stock_quantity in stockDb.items():
        print(f"Stock Name: {stock_name}, Quantity: {stock_quantity}, Price: {pricesDb[stock_name]}")

    

def modify_stock():
    # Here you can add functionality to modify the stock information
    stock_name = input("Enter the stock name to modify: ")
    if stock_name in stockDb:
        new_quantity = input("Enter the new quantity of stocks: ")
        new_quantity = int(new_quantity)
        stockDb[stock_name] = new_quantity
        print(f"Stock {stock_name} quantity updated to {new_quantity}.")
    else:
        print("Stock not found in the wallet.")
    

def delete_stock():
    # Here you can add functionality to delete a stock from the wallet
    stock_name = input("Enter the stock name to delete: ")
    if stock_name in stockDb:
        del stockDb[stock_name]
        print(f"Stock {stock_name} deleted from the wallet.")
    else:
        print("Stock not found in the wallet.")

def search_stock():
    # Here you can add functionality to search for a stock in the wallet
    stock_name = input("Enter the stock name to search: ")
    if stock_name in stockDb:
        print(f"Stock Name: {stock_name}, Quantity: {stockDb[stock_name]}, Price: {pricesDb[stock_name]}")
    else:
        print("Stock not found in the wallet.")
def actualValue():
    total_value = 0.0
    for stock_name, stock_quantity in stockDb.items():
        if stock_name in pricesDb:
            total_value += stock_quantity * pricesDb[stock_name]
    return total_value

def menu():
    while True:
        print("\nCurrent Wallet Value: ${:.2f}".format(actualValue()))

        print("\nMenu:")
        print("1. Insert Stock")
        print("2. View Stocks")
        print("3. Modify Stock")
        print("4. Delete Stock")
        print("5. Search Stock")
        print("6. Exit")


        choice = input("Enter your choice: ")

        if choice == '1':
            insert_stock()
        elif choice == '2':
            view_stocks()
        elif choice == '3':
            modify_stock()
        elif choice == '4':
            delete_stock()
        elif choice == '5':
            search_stock()
        elif choice == '6':
            print("Exiting the stock wallet. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

def main():
    print("Welcome to your stock wallet!")
    print("This project is a simple stock wallet. For the moment, it only lets you insert stocks.")
    print("In the future, it will have KPIs and everything.")
    menu();
    # Here you can add functionality to insert stocks and manage the wallet

main();