def solve_problem(s):
    b_strings = []
    current_b_string = ''

    count_L = 0
    count_R = 0

    for char in s:
        if char == 'L':
            count_L = count_L + 1
        else:
            count_R = count_R + 1

        current_b_string = current_b_string + char

        if count_L == count_R:
            b_strings.append(current_b_string)
            current_b_string = ''

    l = len(b_strings)
    print(l)
    for str in b_strings:
        print(str)


test = int(input().strip())
for i in range(test):
    s = input()
    solve_problem(s)
