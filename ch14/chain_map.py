import collections

stock_a = {
    "apple": 2,
    "banana": 12,
    "mango": 6,
}

stock_b = {
    "mango": 12,
    "orange": 25,
    "strawbarrey": 10
}

inventory = collections.ChainMap(stock_a, stock_b)
inventory_2 = stock_a | stock_b

print(inventory['apple'])
print(inventory['mango'])
print(inventory['orange'])

print(inventory_2)

