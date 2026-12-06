from discounts.coupon_decorator import CouponDecorator

class FixedAmountCoupon(CouponDecorator):
    def __init__(self, discount, amount: float):
        super().__init__(discount)
        self.amount = amount
        
    def calculate_discount(self, subtotal: float) -> float:
        previous_discount = self.discount.calculate_discount(subtotal)
        remaining_value = subtotal - previous_discount
        new_discount = min(self.amount, remaining_value)
        return previous_discount + new_discount