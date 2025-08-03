import pprint

nums = [['A'], ['B'], ['C'], ['D'], ['E']]

nums.sort(reverse=True)
pprint.pprint(nums)

names = [
    {"first_name": "John", "last_name": "Doe"},
    {"first_name": "Jane", "last_name": "Smith"},
    {"first_name": "Alice", "last_name": "Johnson"},
    {"first_name": "Bob", "last_name": "Brown"},
    {"first_name": "Charlie", "last_name": "Davis"},
    {"first_name": "Eve", "last_name": "Smith"},
    {"first_name": "Frank", "last_name": "Doe"},
]

names.sort(key=lambda person: person['first_name'])

pprint.pprint(names)

# print("-----After first name sort------")

# names.sort(key=lambda name: name['first_name'])

# pprint.pprint(names)

# print("-----After last name sort------")

# names.sort(key=lambda name: name['last_name'])

# pprint.pprint(names)