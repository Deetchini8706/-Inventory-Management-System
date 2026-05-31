from database import conn, cursor

def delete_product():

    pid = int(input("Enter Product ID to Delete: "))

    cursor.execute(
        "DELETE FROM products WHERE id=?",
        (pid,)
    )

    conn.commit()

    print("Deleted Successfully!")