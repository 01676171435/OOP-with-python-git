from abc import ABC, abstractmethod
from datetime import datetime


class Ride_Sharing:
    def __init__(self, company_name) -> None:
        self.campany_name = company_name
        self.riders = []
        self.drivers = []
        self.rides = []

    def add_rider(self, rider):
        self.riders.append(rider)

    def add_driver(self, driver):
        self.drivers.append(driver)

    def __repr__(self) -> str:

        return f'{self.campany_name} with riders:{len(self.riders)} and driver:{len(self.drivers)}'


class User(ABC):
    def __init__(self, name, email, nid):
        self.name = name
        self.email = email
        self.__id = 0
        self.__nid = nid
        self.wallet = 0

    @abstractmethod
    def display_profile(self):
        raise NotImplementedError


class Rider(User):
    def __init__(self, name, email, nid, current_location, initial_amount):
        self.current_ride = None
        self.current_location = current_location
        self.wallet = initial_amount
        super().__init__(name, email, nid)

    def display_profile(self):
        print(f'Rider: with name:{self.name} and email:{self.email}')

    def load_cash(self, amount):
        if amount > 0:
            self.wallet += amount

    def update_location(self, current_location):
        self.current_location = current_location

    def request_ride(self, ride_sharing, destination):
        if not self.current_ride:
            # akhane self argument pia object je object diya request_ride call kora hoyca
            ride_request = Ride_Request(self, destination)
            # ride_sharing.drivers ar modda accea ride_sharing ja argument receive kora niya_jao , niya_jao company ar driver list
            ride_matcher = Ride_Matching(ride_sharing.drivers)
            self.current_ride = ride_matcher.find_driver(ride_request)

    def show_current_ride(self):
        print(self.current_ride)


class Drivar(User):
    def __init__(self, name, email, nid, current_location):
        super().__init__(name, email, nid)
        self.current_location = current_location
        self.wallet = 0

    def display_profile(self):
        print(f'Driver with name:{self.name} and email: {self.email}')

    def accept_ride(self, ride):
        ride.set_driver(self)  # ai line ta buzi nie


class Ride:
    def __init__(self, start_location, end_location) -> None:
        self.start_location = start_location
        self.end_location = end_location
        self.rider = None
        self.driver = None
        self.start_time = None
        self.end_time = None
        self.estimated_fare = None

    def set_driver(self, driver):
        self.driver = driver

    def start_ride(self):
        self.start_time = datetime.now()

    def end_ride(self, rider, amout):
        self.end_time = datetime.now()

        self.rider.wallet -= self.estimated_fare
        self.driver.wallet += self.estimated_fare

    def __repr__(self) -> str:
        if self.driver:
            return f'Ride details: Started from {self.start_location} to {self.end_location}. Driver: {self.driver.name}'
        else:
            return f'Ride details: Started from {self.start_location} to {self.end_location}. No driver assigned yet.'


class Ride_Request:
    def __init__(self, rider, end_location) -> None:
        self.rider = rider
        self.end_location = end_location


class Ride_Matching:
    def __init__(self, drivers) -> None:
        self.available_drivers = drivers

    def find_driver(self, ride_request):
        if len(self.available_drivers) > 0:
            driver = self.available_drivers[0]
            # akha ne ride_request holo akta object
            # akha ne ride_request theke rider ar current_location a dokci  rider ar modda ja name acce shie namya object toyari korar somie
            # current_location ar value set kora daya hoyca sheie value ta paba ride_request.rider.current_location
            # Ride request class rider set kore
            ride = Ride(ride_request.rider.current_location,
                        ride_request.end_location)
            # akha ne driver diya accept_ride funtion access korta partaci karon driver ar modda ja name acce shie namya object toyri
            # kora hoyca Driver class ar
            driver.accept_ride(ride)
            # akhane ride holo object Ride class ar ja return kortaci self.current_ride a  def show_current_ride funtion ta call korla
            # Ride class ar repe funtion ta call hoba karon self.current_ride ar modda ride object ta chola gache
            return ride


class Vehicle(ABC):
    speed = {

        'car': 50,
        'bike': 60,
        'cng': 15
    }

    def __init__(self, vehicle_type, license_plate, rate):
        self.vehicle_type = vehicle_type
        self.license_plate = license_plate
        self.rate = rate

    @abstractmethod
    def start_drive(self):
        pass


class Car(Vehicle):
    def __init__(self, vehicle_type, license_plate, rate):
        super().__init__(vehicle_type, license_plate, rate)

    def start_drive(self):
        start_status = 'unabailable'


class Bike(Vehicle):
    def __init__(self, vehicle_type, license_plate, rate):
        super().__init__(vehicle_type, license_plate, rate)

    def start_drive(self):
        self.status = 'unabailable'


niye_jao = Ride_Sharing('Niye jao')
sakib = Rider('sakib khan', 'sakib@khan.com', 1254, 'mohakhali', 1200)
niye_jao.add_rider(sakib)
kala_pakhi = Drivar('kala pakhi', 'kala@sada.com', 5648, 'gulshan 1')
niye_jao.add_driver(kala_pakhi)
sakib.request_ride(niye_jao, 'gazipur')
sakib.show_current_ride()
hasan = Rider('hasan', 'hasan@yahoo.com', 5648, 'danmondi', 1200)
niye_jao.add_rider(hasan)
hasan.request_ride(niye_jao, 'kholna')
hasan.show_current_ride()
