from discounts.discount import Discount

class NoDiscount(Discount):
    def calculate_discount(self, subtotal: float) -> float:
        return 0.0