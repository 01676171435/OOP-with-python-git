def find_odd_number(num):
    if (num % 2 == 1):
        return num
    else:
        return 0


def sum_odd_numbers_between(x, y):
    if (x > y):
        x, y = y, x

    total_sum = 0
    for num in range(x+1, y):
        kan = find_odd_number(num)
        total_sum = total_sum + kan

    return total_sum


T = int(input().strip())

for num in range(T):

    x, y = map(int, input().split())
    result = sum_odd_numbers_between(x, y)
    print(result)
