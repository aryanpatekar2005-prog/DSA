class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

class LinkedList:
    def __init__(self):
        self.head=None

    def append(self,data):
        new_node=Node(data)
        if self.head==None:
            self.head=new_node
            return
        temp=self.head
        while temp.next:
            temp=temp.next
        temp.next=new_node

    def display(self):
        temp=self.head
        elements=[]
        while temp:
            elements.append(str(temp.data))
            temp=temp.next
        elements.append("None")
        print("->".join(elements))

    def insert(self,data,pos):
        new_node=Node(data)

        if pos==1:
            new_node.next=self.head
            self.head=new_node
            return
        
        temp=self.head
        current_pos=1

        
        while temp and current_pos<pos-1:
            temp=temp.next
            current_pos+=1

        if not temp:
            print(f"Error: Position {pos} out of bounds.")
            return
        
        new_node.next=temp.next
        temp.next=new_node

    def delete(self,pos):
        if pos==1:
            self.head=self.head.next
            return
        temp=self.head
        current_pos=1

        while temp and current_pos<pos-1:
            temp=temp.next
            current_pos+=1

        if not temp or not temp.next:
            print(f"Error Position {pos} out of bounds.")
            return 

        temp.next=temp.next.next

    def reverse(self):
        current=self.head
        prev=None

        while current:
            next_node=current.next
            current.next=prev
            prev=current
            current=next_node

        self.head=prev

    def search(self,value):
        temp=self.head
        pos=1
        while temp:
            if temp.data==value:
                return print(f"Found at position:{pos}!")
            temp=temp.next
            pos+=1
        if not temp:
            return print("Not found!")
        


ll=LinkedList()
ll.append(45)
ll.append(38)
ll.append(65)
ll.append(76)
ll.append(98)
print("Linkedlist as follows:")
ll.display()

ll.insert(32,2)
print("after insertion:")
ll.display()

ll.delete(4)
print("After deleting 4th pos:")
ll.display()          

ll.reverse()
print("after reverse:")
ll.display()

ll.search(32)
ll.display()