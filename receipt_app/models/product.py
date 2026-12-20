class Product:
    unit = "pcs"

    def __init__(self, name: str, price: float, quantity: float) -> None:
        self.name = name
        self.price = price
        self.quantity = quantity

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        value = value.strip()
        if not value:
            raise ValueError("Product name cannot be empty")
        self._name = value

    @property
    def quantity(self) -> float:
        return self._quantity


    @quantity.setter
    def quantity(self, value: float) -> None:
        value = self._convert_quantity(value)
        if value <= 0:
            raise ValueError("Quantity must be positive")
        self._quantity = value

    @property
    def price(self) -> float:
        return self._price

    @price.setter
    def price(self, value: float) -> None:
        value = float(value)
        if value <= 0:
            raise ValueError("Price must be positive")
        self._price = value


    def _convert_quantity(self, value: float) -> float:
        return int(value)

    @property
    def total_price(self) -> float:
        return round(self.price * self.quantity, 2)

    def __str__(self) -> str:
        return (
            f"{self.name} | {self.quantity} {self.unit} x {self.price:.2f} uah "
            f"= {self.total_price:.2f} uah"
        )