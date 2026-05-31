from database import conn, cursor

def update_product():

    pid = int(input("Enter Product ID: "))

    quantity = int(input("Enter New Quantity: "))
    price = float(input("Enter New Price: "))

    cursor.execute(
        "UPDATE products SET quantity=?, price=? WHERE id=?",
        (quantity, price, pid)
    )

    conn.commit()

    print("Updated Successfully!")