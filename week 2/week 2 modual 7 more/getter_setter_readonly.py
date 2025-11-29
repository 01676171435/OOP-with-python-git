class User:
    def __init__(self, name, age, money) -> None:
        self.name = name
        self._age = age
        self.__money = money

    # # getter without any setter is readonly attribute
    # @property
    # def age(self):
    #     return self._age

    # getter
    @property
    def salary(self):
        return self.__money

    # setter
    @salary.setter
    def salary(self, value):
        if value < 0:
            return 'salary can not be nagative'
        self.__money = self.__money-value


sumsu = User('kopa', 21, 12000)
# print(sumsu.__money)
# print(sumsu.salary)
# print(sumsu._age)
# print(sumsu.age)
# print(sumsu.salary())
print(sumsu.salary)
sumsu.salary = 1000
print(sumsu.salary)
