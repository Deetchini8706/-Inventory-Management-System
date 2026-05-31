from database import cursor

def view_products():

    cursor.execute("SELECT * FROM products")

    products = cursor.fetchall()

    print("\nID\tNAME\tQTY\tPRICE")
    print("-"*40)

    for p in products:
        print(f"{p[0]}\t{p[1]}\t{p[2]}\t₹{p[3]}")