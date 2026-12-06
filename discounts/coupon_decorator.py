from discounts.discount import Discount

class CouponDecorator(Discount):
    def __init__(self, discount: Discount):
        self.discount = discount
        
    def calculate_discount(self, subtotal) -> float:
        return self.discount.calculate_discount(subtotal)