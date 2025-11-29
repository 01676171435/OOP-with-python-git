# class User:
#     def __init__(self, email, password):
#         self.email = email
#         self.password = password


# class Customer(User):
#     def __init__(self, email, password):
#         super().__init__(email, password)

#     def create_account(self):
#         # Additional customer-specific account creation logic can go here
#         print("Customer account created with email:", self.email)


# class Seller(User):
#     def __init__(self, email, password):
#         super().__init__(email, password)
#         self.products = []

#     def create_account(self):
#         # Additional seller-specific account creation logic can go here
#         print("Seller account created with email:", self.email)

#     def publish_product(self, product):
#         self.products.append(product)
#         print("Product published by seller", self.email, ": ", product)


class name:
    def __init__(self, Roll):
        self.Roll = Roll

    def add_customename(self, name):
        self.nam = name


karim = name(1)
nawaz = name(2)
tushar = name(3)

karim.add_customename('L')
tushar.add_customename('lll')
print(karim.nam)
print(tushar.Roll)
print(tushar.nam)
# kala.add_customename('n')
