class Node:
    def __init__(self, value):
        self.next = None
        self.prev = None
        self.value = value


class Deque:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def get(self, index):
        if index >= self.size:
            raise IndexError("Index out of bound")
        else:
            current = self.head
            start = 0
            while start < index:
                current = current.next
                start += 1
            
            return current.value

    def items(self) -> list:
        current = self.head
        items = []
        
        while current:
            items.append(current.value)
            current = current.next

        return items
    
    def add_end(self, value):
        node = Node(value)

        if not self.tail:
            self.head = node
            self.tail = node
        else:
            node.prev = self.tail
            self.tail.next = node
            self.tail = node

        self.size += 1
    
    def add_start(self, value):
        node = Node(value)

        if not self.head:
            self.head = node
            self.tail = node
        else:
            node.next = self.head
            self.head.prev = node
            self.head = node

        self.size += 1

    def remove_start(self):
        if not self.head:
            raise IndexError("No head to remove")
        else:
            self.head = self.head.next
            if self.head:
                self.head.prev = None
            else:
                self.tail = None

        self.size -= 1

    def remove_end(self):
        if not self.tail:
            raise IndexError("No tail to remove")
        else:
            self.tail = self.tail.prev
            if self.tail:
                self.head.next = None
            else:
                self.head = None

        self.size -= 1


#---------------

items = Deque()

items.add_end('Apple')
items.add_end('Mango')
items.add_end('Banana')

print(items.items(), items.size)

print(items.get(-100))