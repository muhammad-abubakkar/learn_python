words = {
    "Germany": "Deutschland",
    "Spain": "Spanien",
    "Greece": "Griechenland"
}

with open('./output.txt', 'r+') as fobj:
    for eng in words:
        fobj.write(f"{eng} {words[eng]}\n")