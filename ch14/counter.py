from pprint import pprint
from collections import Counter

with open('../files/eng_easy.txt') as eng_easy_file:
    eng_easy_counter_update = Counter([])
    
    for line in eng_easy_file.readlines():
        words = line.lower().strip('.').split()
        eng_easy_counter_update.update(words)

print(eng_easy_counter_update)

