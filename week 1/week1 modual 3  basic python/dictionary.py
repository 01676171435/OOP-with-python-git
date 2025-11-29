person = {'name': 'kala pakhi',
          'address': 'kaliapur', 'age': 23, 'job': 'bekar'}
print(person)
print(person['job'])
print(person.keys())
print(person.values())
person['language'] = 'python'
person['name'] = 'sada pakhi'
del person['age']


for key, value in person.items():
    print(key, value)


number = [12, 56, 98, 78, 56, 12, 6, 98]
for i, num in enumerate(number):
    print(i, num)
