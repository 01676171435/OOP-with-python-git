import math

def timer(func):
    def inner(n):
        print('time started')
        func(n)
        print('time ended')
        return 30
    return inner


# @timer
def get_factorial(n):
    print('factorial starting')
    result = math.factorial(n)
    print(f'factorial of {n} is:{result}')


# get_factorial(5)
timer(get_factorial)(5)
