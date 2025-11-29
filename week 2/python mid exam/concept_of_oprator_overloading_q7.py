class Person:
    def __init__(self, name, age, height, weight):
        self.name = name
        self.age = age
        self.height = height
        self.weight = weight


class Cricketer(Person):
    def __init__(self, name, age, height, weight):
        super().__init__(name, age, height, weight)

    def __lt__(self, other):
        return self.age < other.age


Sakib = Cricketer('Sakib', 38, 68, 91)
Mushfiq = Cricketer('Mushfiq', 36, 55, 82)
Mustafiz = Cricketer('Mustafiz', 27, 69, 86)
Riyad = Cricketer('Riyad', 39, 72, 92)

players = [Sakib, Mushfiq, Mustafiz, Riyad]

y_player = min(players)
print(y_player.name)

# question: akhane y_player variable ar modda age upor bitti kora compare hocca karon oprator overloading
# ar jonno age attribute babohar cora hocca
# kinto kibaba compare hocca ta amra boztacina
