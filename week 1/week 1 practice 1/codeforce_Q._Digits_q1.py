

# Test = int(input().strip())
# for num in range(Test):
#     print(1)


def print_digits_from_right_to_left(number):

    number_str = str(number)
    digits = " ".join(number_str[::-1])
    print(digits)


T = int(input().strip())

for num in range(T):

    N = int(input().strip())
    print_digits_from_right_to_left(N)
