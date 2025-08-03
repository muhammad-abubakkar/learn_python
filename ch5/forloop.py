person = {
    "name": "Abu Bakkar"
}

fruits = ["Apple", "Mango", "Banana"]

for attr in person:
    print(attr + ": " + person[attr])
else:
    print("All done!")


for fruit in fruits:
    print("Buy: " + fruit)
else:
    print("All in cart")

for val in range(1, len(fruits) + 1, 2):
    print("Now is " + str(val))


if (totalFruits := len(fruits)) > 2:
    print("You have full cart: ", totalFruits)
