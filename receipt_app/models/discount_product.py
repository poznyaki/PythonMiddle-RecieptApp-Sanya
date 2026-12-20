from receipt_app.models.product import Product

class DiscountProduct(Product):
    def __init__(self, name: str, price: float, quantity: float, discount: float):
        super().__init__(name, price, quantity)
        self.discount = discount

    @property
    def discount(self) -> float:
        return self._discount

    @discount.setter
    def discount(self, value: float) -> None:
        value = float(value)
        if not 0 < value < 100:
            raise ValueError("Discount must be between 0 and 100")
        self._discount = value

    @property
    def total_price(self) -> float:
        full_price = super().total_price
        return round(full_price * (1 - self.discount / 100), 2)

    def __str__(self) -> str:
        return f"{super().__str__()} (-{self.discount}%)"

disc1 = DiscountProduct("banana", 20, 2, 11)

print(disc1)