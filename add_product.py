from database import conn, cursor

def add_product():
    name = input("Enter Product Name: ")
    quantity = int(input("Enter Quantity: "))
    price = float(input("Enter Price: "))

    cursor.execute(
        "INSERT INTO products(name, quantity, price) VALUES(?,?,?)",
        (name, quantity, price)
    )

    conn.commit()
    print("Product Added Successfully!")