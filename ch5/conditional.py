x = 20
if x == 10:
    print("x is equal to 10")


if x == 5:
    print("x is equal to 5")
elif x == 10:
    print("x is equal to 10")
elif x == 7:
    print("x is equal to 7")
else:
    print("x is unknown")


age = (10 if x == 10 else 20)

print("age is 10" if age == 10 else "age is 20")

# const age = x === 10 ? 10 : 20

if age < 25:
    pass
elif age < 21:
    print("age is less than 10")


while age > 25:
    pass
else:
    print("age is less than 25")

for i in range(1, 10):
    pass
else:
    print("range is done")