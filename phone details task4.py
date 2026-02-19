class Mobile:

    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price

    def apply_discount(self, discount_amount):
        self.price -= discount_amount
        print("Discount Applied:", discount_amount)

    def display_mobile(self):
        print("Brand:", self.brand)
        print("Model:", self.model)
        print("Price:", self.price)



mobile1 = Mobile("Samsung", "Galaxy A15", 20000)

mobile1.display_mobile()
mobile1.apply_discount(2000)
mobile1.display_mobile()
