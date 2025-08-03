from collections import namedtuple

Book = namedtuple("Book", ["class"])

python = Book(['Python'])

print(python)