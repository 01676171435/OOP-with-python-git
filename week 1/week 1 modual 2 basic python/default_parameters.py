
def sum(num1, num2, num3=0):
    result = num1 + num2+num3
    return result


total = sum(99, 11, 12)
print('total', total)


def all_sum(num1, num2, *number):
    print(number)
    for num in number:
        print(num)


total = all_sum(45, 46, 89, 11, 81)
