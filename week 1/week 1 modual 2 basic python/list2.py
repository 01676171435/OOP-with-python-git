numbers = [12, 45, 98, 68]
numbers.append(56)
print(numbers)

numbers.insert(2, 81)
print(numbers)

numbers.remove(98)
print(numbers)


if (45 in numbers):
    numbers.remove(45)
    print(numbers)


last = numbers.pop()
print(last, numbers)

index = numbers.index(12)
print(index)

shorted = numbers.sort()
print(numbers)

numbers.reverse()
print(numbers)
