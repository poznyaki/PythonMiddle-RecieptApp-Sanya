from receipt_app.models.product import Product

class WeightProduct(Product):
    unit = "kg"

    def _convert_quantity(self, value: float) -> float:
        return round(float(value), 3)