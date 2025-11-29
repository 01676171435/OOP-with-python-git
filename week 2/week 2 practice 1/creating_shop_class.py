class Product:
    def __init__(self, name, price, quantity) -> None:
        self.product_name = name
        self.product_price = price
        self.product_quantity = quantity


class Shop:
    def __init__(self) -> None:
        self.__products_price = {}
        self.__products_quantity = {}

    def add_product(self, name, price, quantity):
        product = Product(name, price, quantity)
        self.__products_price[product.product_name] = product.product_price
        self.__products_quantity[product.product_name] = product.product_quantity

    def buy_product(self, name, quantity):
        if name in self.__products_price:
            if self.__products_quantity[name] >= quantity:
                self.__products_quantity[name] = self.__products_quantity[name]-quantity
                print('congress')

    def show_products(self):
        print('all product price: ', self.__products_price)
        print('all product quantity', self.__products_quantity)


shop1 = Shop()
shop1.add_product('pant', 120, 5)
shop1.add_product('shirt', 120, 4)
shop1.show_products()

shop1.buy_product('pant', 3)
shop1.buy_product('shirt', 2)

shop1.show_products()

shop2 = Shop()
shop2.add_product('iphon', 1000, 5)
shop2.add_product('sumsung', 450, 8)
shop2.show_products()
