from Menu import Pizza, Burger, Drinks, Menu
from Restaurant1 import Restaurant
from Users import Chef, Customer, Server, Manager
from order import Order


def main():
    menu = Menu()
    pizza_1 = Pizza('Shutki Pizza', 600, 'large', ['shutki', 'onion'])
    menu.add_menu_item('pizza', pizza_1)
    pizza_2 = Pizza('Alur Vorta', 400, 'large', ['potato', 'onion', 'oil'])
    menu.add_menu_item('pizza', pizza_2)
    pizza_3 = Pizza('Dal Pizza', '500', 'large', ['dal', 'oil'])
    menu.add_menu_item('pizza', pizza_3)

    burger_1 = Burger('Naga Burger', 1000, 'chicken', ['bread', 'chili'])
    menu.add_menu_item('burger', burger_1)
    burger_2 = Burger('Beef Burger', 1200, 'beef', ['goru', 'haddi'])
    menu.add_menu_item('burger', burger_2)

    coke = Drinks('Coke', 50, True)
    menu.add_menu_item('drinks', coke)
    coffee = Drinks('Mocha Coffee', 300, False)
    menu.add_menu_item('drinks', coffee)

    menu.show_menu()
    restaurant = Restaurant('sai Baba Restaurant', 2000, menu)
    manager = Manager('kala Chan Manager', 5,
                      'kala@chan.com', 'kaliapur', 1500, 'jan 1 2020', 'core')

    restaurant.add_employee('manager', manager)

    chef = Chef('Rustom Baburchi', 6, 'chupe@rustom.com',
                'rustomNagar', 3500, 'Feb 1,2020', 'Chef', 'everything')
    restaurant.add_employee('chef', chef)
    server = Server('Chotu server', 6, 'nai@jai.com',
                    'restaurant', 200, 'March 1 2020', 'server')

    restaurant.add_employee('server', server)

    # show employees
    restaurant.show_employees()

    # customer 1 placing an order
    customer_1 = Customer('Sakib khan', 6, 'king@khan.com', 'banani,', 100000)
    order_1 = Order(customer_1, [pizza_3, coffee])
    customer_1.pay_for_order(order_1)
    restaurant.add_order(order_1)

    # customer one paying for order_1
    restaurant.receive_payment(order_1, 2000, customer_1)
    print('revenue and balance', restaurant.revenue, restaurant.balance)


# call the main
if __name__ == '__main__':
    main()
