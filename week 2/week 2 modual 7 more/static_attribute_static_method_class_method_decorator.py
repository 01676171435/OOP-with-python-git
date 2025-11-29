class Shopping:
    cart = []  # class attribute #static attribute
    origin = 'china'

    def __init__(self, name, location) -> None:
        self.name = name                 # instance attribute
        self.location = location

    def purchase(self, item, price, amount):
        remaining = amount - price
        print(f'buying: {item} for price : {price} and remaining:{remaining}')

    @staticmethod
    def multiply(a, b):
        result = a*b
        print(result)

    @classmethod
    def hudai_dekhi(self, item):
        print(self)
       # print(self.name) i have question here that question is instance attribute is not working here
        print('hudai dekhi kintu kinmu just ac er hawa khaite aschi', item)


basundara = Shopping('basu en dhara', 'not popular location')
# print(basundara.location)
# basundara.purchase('lungi', 500, 1000)
# Shopping.purchase(1, 'apple', 3, 5)
# Shopping.hudai_dekhi(1, 'lungi')
basundara.hudai_dekhi('lungi')

# class method
Shopping.hudai_dekhi('lungi')

# static method
# Shopping.multiply(4, 6)
# basundara.multiply(6, 9)
