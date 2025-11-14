class Stack:
    def __init__(self):
        self.items = []

    def push(self,data):
        self.items.append(data)
        return

    def pop(self):
        if self.is_empty():
            return "Stack is empty"
        else:
            return self.items.pop()
        
    
    def is_empty(self):
        return len(self.items) == 0
    
    def size(self):
        return len(self.items)
    
    def peek(self):
        if self.is_empty():
            return "Stack is empty"
        else:
            return self.items[-1]
        
s = Stack()
s.push(10)
s.push(20)
print(s.peek())  # Output: 20
print(s.pop())   # Output: 20
print(s.is_empty()) # Output: False
print(s.size())  # Output: 1

    
