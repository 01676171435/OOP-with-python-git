# class Shop:
#     cart = []  #cart is a class attribute

#     def __init__(self, buyer):
#         self.buyer = buyer

#     def add_to_cart(self, item):
#         self.cart.append(item)


# mehzbeen = Shop('mehjabeen')
# mehzbeen.add_to_cart('shoes')
# mehzbeen.add_to_cart('phone')
# print(mehzbeen.cart)


class Shop:
    shopping_mall = 'Jamuna'

    def __init__(self, buyer):
        self.buyer = buyer
        self.cart = []  # cart is an instance attribute

    def add_to_cart(self, item):
        self.cart.append(item)


mehjabeen = Shop('mezjabeen')
mehjabeen.add_to_cart('shoe')
mehjabeen.add_to_cart('phone')
print(mehjabeen.cart)

nisho = Shop('nishi night er nisho')
nisho.add_to_cart('hat')
nisho.add_to_cart('watch')
print(nisho.cart)
