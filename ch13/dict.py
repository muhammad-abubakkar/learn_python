from pprint import pprint

food_type = {
    "apple": "fruit",
    "banana": "fruit",
    "carrot": "vegetable",
    "date": "fruit",
    "eggplant": "vegetable",
    "fig": "fruit",
    "grape": "fruit",
}

food_type = dict([("apple", "fruit"),
              ("banana", "fruit"),
              ("carrot", "vegetable"),
              ("date", "fruit"),])

food_type = dict(
    apple="fruit",
    banana="fruit",
    carrot="vegetable",
    date="fruit",)


list_of_foods = ["apple", "banana", "date"]

list_of_fruits = [(food, food_type[food]) for food in list_of_foods]

pprint(list_of_fruits)

fruits = {food: food_type[food] for food in list_of_foods if food in food_type}

pprint(fruits)

pprint(fruits.setdefault("date", "vegetable"))