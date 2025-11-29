
thing = "pen", "tripod", "water bottle", "phone", "web cam", "sunglass"

print(thing)
print(thing[0])
print(thing[-2])
print(thing[3:6])

if "phone" in thing:
    print("exits")

for intem in thing:
    print(intem)

# thing[0] = "wagon"
# print(thing)

print(len(thing))

mega = ([2, 3, 4], [6, 8, 9, 5])
print(type(mega))
print(mega[0])
mega[0][1] = 666
print(mega)
