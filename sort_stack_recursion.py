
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

def insertSorted(st,x):
    if st.is_empty() or st.top() <= x:
        st.push(x)
        return
    top = st.top()
    st.pop()

    insertSorted(st,x)

    st.push(top)



def sorted_stack(st):
    if st.is_empty():
        return
    top = st.top()
    st.pop()

    sorted_stack(st)

    insertSorted(st,top)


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

    sorted_stack(st)

    while not st.is_empty():
        print(st.top(), end=" ")
        st.pop()

main()


