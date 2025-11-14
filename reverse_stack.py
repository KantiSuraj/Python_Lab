class Stack:
    def __init__(self):
        self.items = []
    
    def pop(self):
        if self.is_empty():
            return "Stack is Empty"
        else:
            self.items.pop()

    def push(self,data):
        self.items.append(data)
    
    def top(self):
        if self.is_empty():
            return "Stack is empty"
        return self.items[-1]
    
    def is_empty(self):
        return len(self.items) == 0
    


def insertBottom(st,x):
    if st.is_empty():
        st.push(x)
        return
    top = st.top()
    st.pop()

    insertBottom(st,x)

    st.push(top)



def reverse_stack(st):
    if st.is_empty():
        return
    top = st.top()
    st.pop()

    reverse_stack(st)

    insertBottom(st,top)
def main():  
    st = Stack()
    st.push(11)
    st.push(2)
    st.push(31)
    st.push(3)
    st.push(41)
    st.push(-1)
    st.push(0)
    st.push(1)

    reverse_stack(st)

    while not st.is_empty():
        print(st.top(), end=" ")
        st.pop()

main()