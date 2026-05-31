from database import cursor

def search_product():

    name = input("Enter Product Name: ")

    cursor.execute(
        "SELECT * FROM products WHERE name LIKE ?",
        ('%' + name + '%',)
    )

    products = cursor.fetchall()

    if products:
        print("\nID\tNAME\tQTY\tPRICE")
        print("-"*40)

        for p in products:
            print(f"{p[0]}\t{p[1]}\t{p[2]}\t₹{p[3]}")
    else:
        print("Product Not Found")