# from collections import Counter


# def frequency_array(N, M, A):
#     count = Counter(A)
#     for i in range(1, M + 1):
#         print(count[i])


# # Reading input
# N, M = map(int, input().split())
# A = list(map(int, input().split()))

# # Calling function with provided inputs
# frequency_array(N, M, A)


A, B = map(int, input().split())
K = list(map(int, input().split()))

total = {}

for num in K:
    total[num] = total.get(num, 0) + 1
for i in range(1, B + 1):
    print(total.get(i, 0))
