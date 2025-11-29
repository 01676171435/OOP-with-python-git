def fibonacii(num):
    if (num == 1):
        return 0
    if (num == 2):
        return 1
    return fibonacii(num-1)+fibonacii(num-2)


num = int(input().strip())
result = fibonacii(num)
print(result)
