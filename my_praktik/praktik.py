#cube = (x * x * x for x in range(1, 11)if x % 2 == 0)
#print(list(cube))

#squar = (y * y for y in range(1, 11)if y % 2 == 0)
#print(sum(squar))

#vowels = (z for z in "hello" if z in ["a", "e", "i", "o", "u"])
#print(list(vowels))

#number = range(1, 101)
#filtered_number = list(filter(lambda a: a % 3 == 0 or a % 5 == 0, number))
#average = sum(filtered_number) / len(filtered_number)
#print(average)

from itertools import chain
list1 = [1, 2, 3, 4]
list2 = [3, 4, 5, 6]
list3 = [5, 6, 7, 8]
combined_list = list(set(chain(list1, list2, list3)))
print(combined_list)

people = [
    {"name": "Alice", "age": 25},
    {"name": "Bob", "age": 30},
    {"name": "Charlie", "age": 35},
    {"name": "David", "age": 30},
    {"name": "Eve", "age": 25},
]
filtered_people = list(filter(lambda b: b["age"] == 30, people))
print(filtered_people)
