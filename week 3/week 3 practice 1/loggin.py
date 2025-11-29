
class Customer:

    def __init__(self):
        self. customer_List = {}

    def add_customer(self, name, email, password):
        self.name = name
        self.email = email
        self.password = password

        if self.name not in self.customer_List:
            self.customer_List[self.name] = []

        user_creation = (self.email, self.password)
        self.customer_List[self.name].append(user_creation)

        self.logged_in = False

    def sign_up(self):
        print(f"Signing up {self.email}...successfully")

    def login(self, name, email, password):
        if name in self.customer_List:
            self.logged_in = True
            print(
                f"Welcome,email = {email} and password = {password}! You are now logged in.")
            return
        print("Incorrect email or password. Login failed.")

    def logout(self):
        self.logged_in = False
        print(f"Goodbye, {self.email}. You are now logged out.")


class Seller:
    def __init__(self):
        self. seller_List = {}

    def add_seller(self, name, email, password):
        self.name = name
        self.email = email
        self.password = password

        if self.name not in self.seller_List:
            self.seller_List[self.name] = []
        user_creation = (self.email, self.password)
        self.seller_List[name].append(user_creation)

        self.logged_in = False

    def sign_up(self):
        print(f"Signing up {self.email}...")

    def login(self, seller_name, seller_email, seller_password):
        if self.seller_List[seller_name] is self.seller_List:
            self.logged_in = True
            print(
                f"Welcome, {seller_email} {seller_password}! You are now logged in.")
        else:
            print("Incorrect password. Login failed.")

    def logout(self):
        self.logged_in = False
        print(f"Goodbye, {self.email}. You are now logged out.")


print("Press 1 for sign up as a Customer")
print("Press 2 for sign up as a Seller")

user_choice = int(input("Enter your choice: "))

if user_choice == 1:
    customer_name = input("Enter customer name: ")
    customer_email = input("Enter customer email: ")
    customer_password = input("Enter customer password: ")
    u = Customer()
    u.add_customer(customer_name, customer_email, customer_password)
    u.sign_up()

elif user_choice == 2:
    seller_name = input("Enter seller namae")
    seller_email = input("Enter seller email: ")
    seller_password = input("Enter seller password: ")
    s = Seller()
    s.add_seller(seller_name, seller_email, seller_password)
    s.sign_up()

else:
    print("Invalid choice. Please select 1 or 2.")
# print(u.customer_List)

print('please login in ')
print("Press 1 for Customer")
print("Press 2 for Seller")
user_choice1 = int(input("Enter your choice: "))
if user_choice1 == 1:
    customer_name = input("Enter customer name:")
    customer_email = input("Enter email name:")
    customer_password = input("Enter customer password:")
    u.login(customer_name, customer_email, customer_password)

elif user_choice == 2:
    seller_name = input("Enter seller namae")
    seller_email = input("Enter seller email: ")
    seller_password = input("Enter seller password: ")
    s = Seller()
    s.login(seller_name, seller_email, seller_password)
