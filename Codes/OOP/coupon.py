
class DiscountCoupon:
    def __init__(self, percent):
        self.percent = percent

    def get_discount_on_checkout(self, final_price):
        return round(final_price * self.percent, 2)

    def __gt__(self, other):
        return self.percent > other.percent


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

user_discounts = [
    DiscountCoupon(0.1),
    DiscountCoupon(0.2),
    DiscountCoupon(0.15),
    DiscountCoupon(0.3),
]

if user_discounts[0] > user_discounts[1]:
    print("True")
else:
    print("False")

print(max(user_discounts).get_discount_on_checkout(100_000))
