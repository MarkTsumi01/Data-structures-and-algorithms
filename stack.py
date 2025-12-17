# Excamples of stack operations in Python
# A stack is a data structure that follows the Last In First Out (LIFO) principle.

class Stack:
    def __init__(self):
        self.items = []

    def is_empty(self):
        """Check if the stack is empty."""
        return len(self.items) == 0

    def push(self, item):
        """Add an item to the top of the stack."""
        self.items.append(item)

    def pop(self):
        """Remove and return the item from the top of the stack."""
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self.items.pop()

    def peek(self):
        """Return the item at the top of the stack without removing it."""
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self.items[-1]

    def size(self):
        """Return the number of items in the stack."""
        return len(self.items)
    

gallery = Stack()
gallery.push("Mona Lisa")
gallery.push("Starry Night")    

print (gallery.is_empty())  #check if stack is empty
print (gallery.size()) #get size of stack
print (gallery.peek())   #get top item of stack
print (gallery.pop())    #remove top item of stack  
