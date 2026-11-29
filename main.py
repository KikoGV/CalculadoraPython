



#This project is a simple stock wallet. Thats it. For the moment only lets you insert stocks and thats it. Then in the future will have KPIs and everything

stockDb = {}


def insert_stock():
    stock_name = input("Enter the stock name: ")
    stock_quantity = input("Enter the quantity of stocks: ")
    stock_price = input("Enter the price of the stock: ")

    #Validacion de parametros

    if(stock_quantity != null and stock_price != null):
        stock_quantity = int(stock_quantity)
        stock_price = float(stock_price)
        stockDb[stock_name] = {
                "quantity": stock_quantity,
                "price": stock_price
            }
    else:
        print("Quantity and price cannot be null. Please try again.")

    
    #Requesitos, pedir datos, validar los campos, crer un elemento con los datos.

def view_stocks():
    # Here you can add functionality to view the stocks in the wallet
    print("Viewing stocks is not implemented yet.")

def modify_stock():
    # Here you can add functionality to modify the stock information
    print("Modifying stocks is not implemented yet.")

def delete_stock():
    # Here you can add functionality to delete a stock from the wallet
    print("Deleting stocks is not implemented yet.")

def search_stock():
    # Here you can add functionality to search for a stock in the wallet
    print("Searching stocks is not implemented yet.")



def main():
    print("Welcome to your stock wallet!")
    print("This project is a simple stock wallet. For the moment, it only lets you insert stocks.")
    print("In the future, it will have KPIs and everything.")

    # Here you can add functionality to insert stocks and manage the wallet

main();