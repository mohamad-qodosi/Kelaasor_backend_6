
class DiscountCoupon:
    def __init__(self, percent):
        self.percent = percent

    def get_discount_on_checkout(self, final_price):
        return round(final_price * self.percent, 2)


class CapDiscountCoupon(DiscountCoupon):
    def __init__(self, percent, cap):
        super().__init__(percent)
        self.cap = cap

    def get_discount_on_checkout(self, final_price):
        discount = super().get_discount_on_checkout(final_price)
        return min(discount, self.cap)

test_discount = DiscountCoupon(0.1)
final_price = 100_000
discount = test_discount.get_discount_on_checkout(100000)
print(final_price - discount)

test_discount = CapDiscountCoupon(0.5, 20000)
final_price = 100_000
discount = test_discount.get_discount_on_checkout(100000)
print(final_price - discount)
