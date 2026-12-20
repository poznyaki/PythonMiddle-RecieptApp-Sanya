from receipt_app.models.product import Product

class Cart:
    def __init__(self, products: list[Product] | None = None) -> None:
        self.products: list[Product] = products if products is not None else []

    def add_product(self, product: Product) -> None:
        for current in self.products:
            if current.name.lower() == product.name.lower():
                current.quantity += product.quantity
                return
        self.products.append(product)

    def remove_by_number(self, number: int) -> Product:
        if number < 1 or number > len(self.products):
            raise IndexError(f"Number must be between 1 and {len(self.products)}")
        return self.products.pop(number - 1)

    def remove_by_name(self, name: str) -> Product:
        for product in self.products:
            if product.name.upper() == name.strip().upper():
                self.products.remove(product)
                return product
        raise ValueError(f"Product '{name}' not found")

    def calculate_total(self) -> float:
        return round(sum(p.total_price for p in self.products), 2)

    def __len__(self) -> int:
        return len(self.products)