
remove = 0
N = int(input())
a = list(map(int, input().split()))

dic = {}
for num in a:
    dic[num] = dic.get(num, 0) + 1

for num, freq in dic.items():
    if num > freq:
        remove = remove + (num-freq)
    elif num < freq:
        remove = remove + (freq-num)

print(remove)


# 5
# 2 4 1 4 2
