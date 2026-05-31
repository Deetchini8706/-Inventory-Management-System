from add_product import add_product
from view_product import view_products
from update_product import update_product
from delete_product import delete_product
from search_product import search_product

while True:

    print("\n===== INVENTORY MANAGEMENT SYSTEM =====")
    print("1. Add Product")
    print("2. View Products")
    print("3. Update Product")
    print("4. Delete Product")
    print("5. Search Product")
    print("6. Exit")

    choice = input("Enter Choice: ")

    if choice == '1':
        add_product()

    elif choice == '2':
        view_products()

    elif choice == '3':
        update_product()

    elif choice == '4':
        delete_product()

    elif choice == '5':
        search_product()

    elif choice == '6':
        print("Thank You")
        break

    else:
        print("Invalid Choice")