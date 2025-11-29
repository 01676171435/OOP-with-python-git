def add(x): return x*2


result = add(44)
print(result)


numbers = [12, 56, 98, 78, 56, 12, 6, 98]
doubled_nums = map(lambda x: x*2, numbers)

print(list(doubled_nums))

actors = [

    {'name': 'sabana', 'age': 65},
    {'name': 'sabnoor', 'age': 64},
    {'name': 'sabila noor', 'age': 30},
    {'name': 'srabonti', 'age': 38}

]

juniors = filter(lambda actor: actor['age'] < 40, actors)
print(list(juniors))

# doubled = lambda num: num*2
