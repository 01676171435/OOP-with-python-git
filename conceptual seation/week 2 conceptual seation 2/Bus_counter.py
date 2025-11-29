class User:
    def __init__(self, username, password) -> None:
        self.username = username
        self.password = password


class Bus:
    def __init__(self, coach, driver, arrival, departure, from_des, to):
        self.coach = coach
        self.driver = driver
        self.arrival = arrival
        self.departure = departure
        self.from_des = from_des
        self.to = to
        self.seat = ["Empty" for i in range(20)]


# b = Bus(2, "Rahim", "12pm", "12:30pm", 'Dhaka', 'chittagong')
# print(vars(b))


class Phitron:
    total_bus = 5
    total_bus_lst = []

    def add_bus(self):

        bus_no = int(input("Enter Bus No :"))
        flag = 1
        for w in self.total_bus_lst:
            if bus_no == w['coach']:

                print("Bus Already Added")
                flag = 0
                break
        if flag:
            bus_driver = input("Enter Bus Driver Name :")
            bus_arrival = input('Enter Bus arrival Time : ')
            bus_departure = input('Enter Bus Departur Time : ')
            bus_from = input("Enter Bus start from : ")
            bus_to = input('Enter Bus Destination : ')
            self.new_bus = Bus(bus_no, bus_driver, bus_arrival,
                               bus_departure, bus_from, bus_to)
            # akhane self.new_bus object ar modda Bus class instance attribute golo yache abong akta instance attribute
            # yache self.seat jar modda 20 'Empty' yache sob golu instance attribute abong tader value golu
            # dictionary moto kora set hoba self.total_bus_lst list  ar  modda akhane instance attribute golu hocca 'key'
            # abong instance attribute ar value golu hocca key ar value
            # akhane self.seat ja instance attribute yache jar modda 20 ta 'Empty' yache potek akter jonno
            # index toyri hobe 0 theka
            self.total_bus_lst.append(vars(self.new_bus))
            print("Bus addedd successfully")


# company = Phitron()
# company.add_bus()


class Counter(Phitron):
    user_lst = []

    def reservation(self):

        bus_no = int(input("Enter Bus No: "))

        for w in self.total_bus_lst:
            if bus_no == w['coach']:
                passenger = input("Enter your name : ")
                seat_no = int(input("Enter Seat No : "))
                if seat_no > 20:
                    print("No seats Available !!!")
                elif w['seat'][seat_no-1] != 'Empty':
                    print('seat Alreay Booked')
                else:
                    w['seat'][seat_no] = passenger
            else:
                print("No Bus Available")

        for bus in self.total_bus_lst:
            print(bus['seat'])

    def show_Bus_Info(self):
        bus_no = int(input("Enter Bus Number : "))

        for w in self.total_bus_lst:
            if bus_no == w['coach']:
                print('*'*50)
                print()
                print(f"{' '*10}{'#'*10} BUS INFO {'#'*10}")
                print(f'Bus Number : {bus_no} /t/t/t Driver : {w["driver"]}')
                print(
                    f'Arrival : {w["arrival"]}/t/t/t Departure Time : {w["departure"]}\n From: \t{w["from_des"]} \t\t\t To: \t{w["to"]}')

                a = 1
                for i in range(5):
                    for j in range(2):
                        print(f"{a}.{w['seat'][a-1]}", end="\t")
                        a += 1
                    for j in range(2):
                        print(f"{a}.{w['seat'][a-1]}", end="\t")
                        a += 1
                    print()
                    print("*"*50)

    def get_users(self):
        return self.user_lst

    def create_account(self):
        name = input("Enter Your Username : ")
        password = input("Enter Your Password :")
        self.new_user = User(name, password)
        self.user_lst.append(vars(self.new_user))

    def available_buses(self):
        if len(self.total_bus_lst) == 0:
            print("No Buses Availabail\n")
        else:
            print('*'*50)
            for bus in self.total_bus_lst:
                print()
                print(f"{''*10}{'#'*10} Bus{bus['coach']} INFO {'#'*10}")
                print(
                    f'Bus Number : {bus["coach"]} /t Driver :{bus["driver"]}')
                print(
                    f'Arrival : {bus["arrival"]}/t Departure Time : {bus["departure"]}\n From: \t{bus["from_des"]} \t To: \t{bus["to"]}')


while True:
    company = Phitron()
    b = Counter()
    print("1. create an account \n2. Login to your account \n3.EXIT")
    user_input = int(input("Enter Your choice : "))

    if user_input == 3:
        break
    elif user_input == 1:
        b.create_account()
    elif user_input == 2:
        name = input("Enter your username : ")
        password = input("Enter your password: ")

        if name == "admin" and password == "123":
            isAdmin = True
        if isAdmin == False:
            for user in b.get_users():
                if user['username'] == name and user['password'] == password:
                    flag = 1
                    break
            if flag:
                while True:
                    print(f"\n{''*10}Welcome to BUS TICKET Booking system")
                    print(
                        "1.Abailable Buses\n2.Show Bus Info \n3.Reservstion \n4.ExIT ")
                    a = int(input("Enter Your Choice ."))
                    if a == 4:
                        break
                    elif a == 1:
                        b.available_buses()
                    elif a == 2:
                        b.show_Bus_Info()
                    elif a == 3:
                        b.reservation()
            else:
                print("NO Username Found")

        else:
            while True:
                print(
                    f'\n{" "*10}Hello ADmiN Welcome to Bus TIcket BookIng System ')
                print(
                    "1.Add Bus \n2.availavail buses \n3. Show Bus Info \n4.ExiT")
                a = int(input("Enter Your choice : "))
                if a == 4:
                    break
                elif a == 1:
                    b.add_bus()
                elif a == 2:
                    b.available_buses()
                elif a == 3:
                    b.show_Bus_Info()


# company = Phitron()
# company.add_bus()
# c = Counter()
# c.reservation()
