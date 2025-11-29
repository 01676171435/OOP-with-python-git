from shopping_app import User, Customer, Seller


def main():
    print("Press 1 for Customer")
    print("Press 2 for Seller")

    user_choice = input(int("Enter your choice: "))

    if user_choice == 1:
        customer_email = input("Enter customer email: ")
        customer_password = input("Enter customer password: ")
        customer = Customer(customer_email, customer_password)
        customer.create_account()

    elif user_choice == 2:
        seller_email = input(int("Enter seller email: "))
        seller_password = input("Enter seller password: ")
        seller = Seller(seller_email, seller_password)
        seller.create_account()
        product_name = input("Enter product name to publish: ")
        seller.publish_product(product_name)

    else:
        print("Invalid choice. Please select 1 or 2.")


if __name__ == "__main__":
    main()
