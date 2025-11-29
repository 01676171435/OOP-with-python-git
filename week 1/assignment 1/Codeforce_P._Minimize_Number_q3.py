N = int(input())
a = list(map(int, input().split()))
f = 0
for num in a:
    if (num % 2 != 0):
        f = 1

if (f == 1):
    print(0)
else:
    count = 0
    while all(num % 2 == 0 for num in a):
        # a = [num // 2 for num in a]
        # for num in a:
        # a = [num//2]
        # for num in a:
        #     print(a)

        for i, num in enumerate(a):
            a[i] = num//2
        count = count + 1

    print(count)

#  3
#  8 12 40
