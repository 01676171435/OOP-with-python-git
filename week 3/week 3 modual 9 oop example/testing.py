

# class driver:
#     def accept_ride(self, ride):
#         ride.set_driver(self)

#     def set_driver(self, driver):
#         self.driver = driver

#     def __repr__(self) -> str:
#         return f'{self.driver} and '


# karim = driver()
# karim.accept_ride('gazipur')
# print(karim)


class Driver:
    def accept_ride(self, ride):
        ride.set_driver(self)

    def set_driver(self, driver):
        self.driver = driver

    def __repr__(self) -> str:
        return f'{self.driver} and '


# Instantiate the Driver class to create an instance
karim = Driver()

# Create a Ride class (assuming it exists)


class Ride:
    def set_driver(self, driver):
        self.driver = driver


# Instantiate the Ride class
gazipur_ride = Ride()

# Use the accept_ride method to associate the driver with the ride
karim.accept_ride(gazipur_ride)
print(karim)
