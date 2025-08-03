words = {}

with open('./dictionary.txt','r') as fobj:
    for line in fobj:
        assignment = line.strip().split(" ")
        if len(assignment) == 2:
            words[assignment[0]] = assignment[1]

while len(search := input("Enter a word: ")) > 0:
    english = None
    german = None

    for eng, germ in words.items():
        if eng == search:
            german = germ
            break
        elif germ == search:
            english = eng
            break

    if german != None:
        print("German word for it is " + german)
    elif (english != None): 
        print("English word for it is " + english)
    else:
        print("Translation not found!")