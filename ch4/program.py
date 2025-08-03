# actual number
secret = 236
# number of tries to guess
tries = 0

max_tries = 5


while (attempt := int(input("Guess: "))) != secret:
    if attempt < secret:
        print("Too small!")
    if attempt > secret:
        print("Too big!")
    
    tries += 1

    if tries >= max_tries:
        print("Max tries used!")    
        break
else:
    print("Great, you guessed in", tries, "tries!")
