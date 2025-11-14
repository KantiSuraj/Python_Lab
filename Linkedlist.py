# Why always self.head and not just head?
# In Python classes, all variables that belong to an object must be accessed using self.
# If you just write head, Python thinks it’s a local variable inside the function, not the object’s variable.


class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

class Linked_List:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self,data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def __insert_at_any_position(self,data,pos): #before any position
        new_node = Node(data)
        if self.head == None or pos == 1:
            new_node.next = self.head
            self.head = new_node
            return
        cnt = 1
        temp = self.head
        while temp:
            if cnt == pos - 1 :
                new_node.next = temp.next
                temp.next = new_node
                break
            temp = temp.next
            cnt += 1


    def insert_at_end(self,data):
        new_node = Node(data)
        if self.head == None:
            new_node.next = self.head
            self.head = new_node
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = new_node

    def delete_head(self):
        if self.head is None:
            print("List is empty!")
            return
        self.head = self.head.next
    
    def delete_at_any_position(self,pos):
        if self.head is None:
            print("List is empty!")
            return
        if pos == 1:
            self.head=self.head.next
            return
        cnt = 1
        temp =self.head
        prev = None
        while temp:
            if cnt == pos:
                prev.next = prev.next.next
                temp.next = None
                break
            prev = temp
            temp =temp.next
            cnt += 1

    def delete_tail(self):
        if self.head is None:
            print("List is empty!")
            return
        if self.head.next == None: 
            self.head = None
            return
        temp = self.head
        while temp.next.next:
            temp = temp.next
        temp.next = None

    def display(self):
        if self.head is None:
            print("List is empty!")
            return
        temp = self.head
        while temp:
            print(temp.data,end=' -> ')
            temp = temp.next
        print("None")

ll = Linked_List()
ll.insert_at_beginning(10)
ll.insert_at_beginning(20)
ll.insert_at_end(30)
ll.insert_at_end(40)

print("Linked List:")
ll.display()

ll.delete_head()
print("After deleting head:")
ll.display()

ll.delete_tail()
print("After deleting tail:")
ll.display()



# ✅ Rule of Thumb:
# If the variable describes the state of the object (like head of a list, size of a stack, balance of a bank account) → use self..
# If the variable is just for temporary calculation inside a method → don’t use self..