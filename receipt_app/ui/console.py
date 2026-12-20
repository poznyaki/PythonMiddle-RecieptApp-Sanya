from receipt_app.models.cart import Cart
from receipt_app.models.product import Product


def show_menu() -> None:
    print(
        """
--- magazine program ---
1. add product to receipt
2. calculate full price
3. show your receipt
4. remove product (by number)
5. exit
"""
    )


def read_positive_float(prompt: str) -> float:
    while True:
        try:
            value = float(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a number.")
            continue
        if value <= 0:
            print("Value must be more than 0.")
            continue
        return value


def read_positive_int(prompt: str) -> int:
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a whole number.")
            continue
        if value <= 0:
            print("Value must be more than 0.")
            continue
        return value


def add_product(cart: Cart) -> None:
    name = input("enter product name: ").strip()
    if not name:
        print("Invalid input! Name must not be empty!")
        return

    quantity = read_positive_int("enter product quantity: ")
    price = read_positive_float("enter product price: ")

    cart.add_product(Product(name, price, quantity))
    print("Product added.")


def show_total(cart: Cart) -> None:
    print(f"your total is {cart.calculate_total():.2f} uah")


def show_receipt(cart: Cart) -> None:
    if not cart.products:
        print("Receipt is empty.")
        return

    for index, product in enumerate(cart.products, start=1):
        print(f"{index}. {product}")
    print("-" * 20)
    show_total(cart)


def remove_product(cart: Cart) -> None:
    if not cart.products:
        print("Receipt is empty.")
        return

    number = read_positive_int("enter product number: ")
    try:
        removed = cart.remove_by_number(number)
    except IndexError as error:
        print(error)
        return
    print(f"Removed product {removed.name} from list")


def main() -> None:
    cart = Cart()

    while True:
        show_menu()
        response = input("select one of the above:\n").strip()

        match response:
            case "1":
                add_product(cart)
            case "2":
                show_total(cart)
            case "3":
                show_receipt(cart)
            case "4":
                remove_product(cart)
            case "5":
                break
            case _:
                print("unknown command. Please enter a number from 1 to 5")


if __name__ == "__main__":
    main()
