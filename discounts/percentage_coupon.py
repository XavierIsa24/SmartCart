from discounts.coupon_decorator import CouponDecorator

class PercentageCoupon(CouponDecorator):
    def __init__(self, discount, percentage: float):
        super().__init__(discount)
        self.percentage = percentage
        
    def calculate_discount(self, subtotal: float) -> float:
        previous_discount = self.discount.calculate_discount(subtotal)
        remaining_value = subtotal - previous_discount
        new_discount = remaining_value * (self.percentage / 100)
        return previous_discount + new_discount