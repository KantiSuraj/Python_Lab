
class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

class Linked_List:
    def __init__(self):
        self.head = None # Class Variable

    def insert_head(self,data):
        new_node = Node(data)
        new_node.next = self.head ##
        self.head = new_node
    
    def insert_end(self,data):
        new_node = Node(data)
        new_node.next = None

        if self.head == None:
            self.head = new_node
        else:
            temp = self.head
            while temp.next:
                temp = temp.next
            temp.next = new_node
            
    
    def insertAtany_pos(self,data,pos):
        new_node = Node(data)
        new_node.next = None
    
        if self.head == None and pos == 1:
            self.head = new_node
            return
        cnt = 1
        temp = self.head
        while temp:
            if cnt == pos -1:
                new_node.next = temp.next
                temp.next = new_node
                break
            temp = temp.next
            cnt += 1
        
        return
    
    def delete_pos(self,pos):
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
    def display(self):
        if self.head is None:
            print("List is empty!")
            return
        temp = self.head
        while temp:
            print(temp.data,end=" ")
            temp = temp.next
        print("\n")

def middle_ll(head):
    fast = head
    slow = head
    fast = fast.next.next
    while(fast and fast.next):
        fast= fast.next.next
        slow=slow.next
    print(f"{slow.next.data} is the middle element")
    slow.next = slow.next.next   


def merge_sorted(head1,head2):
    t1 = head1
    t2 = head2
    dummyNode = Node(-1)
    temp = dummyNode
    while t1 and t2:
        if t1.data < t2.data:
            temp.next = t1
            temp = t1
            t1 = t1.next
        else:
            temp.next = t2
            temp =  t2
            t2 = t2.next
    while t1:
        temp.next = t1
        temp = t1
        t1=t1.next
    while t2:
        temp.next = t2
        temp = t2
        t2 = t2.next
    return dummyNode.next
    


def reverse_ll(head):
    if head == None or head.next == None:
        return head
    new_node = reverse_ll(head.next)
    front  = head.next
    front.next= head
    head.next = None
    return new_node

def main():
    LL =  Linked_List()
    head:Node
    LL.insert_head(10)
    LL.insert_end(20)
    LL.insert_end(30)
    LL.insert_end(40)
    LL.insert_end(50)
    LL.insert_end(60)
    LL.insert_end(70)
    LL.display()
    LL.head = reverse_ll(LL.head) ##have to update head
    LL.display()
    middle_ll(LL.head)
    LL.display()
        
main()