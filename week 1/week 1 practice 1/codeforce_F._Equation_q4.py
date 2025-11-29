def custom_power(base, exponent):
    # Custom power function to calculate base^exponent
    if (exponent == 0):
        return 0

    result = 1
    for _ in range(exponent):
        result *= base
    return result


def equation_result(X, N):
    S = 0
    for i in range(0, N+1, 2):
        S += custom_power(X, i)
    return S


# Input reading
X, N = map(int, input().split())

# Calculate and print the result
result = equation_result(X, N)
print(result)
