class Node:

  def __init__(self, data):
    self.data = data
    self.next = None
    self.prev = None

class DoublyLinkedList:

  def __init__(self):
    self.head = None

  def append(self, data):
    new_node = Node(data)
    if not self.head:
      self.head = new_node
      return

    temp = self.head
    while temp.next:
      temp = temp.next

    temp.next = new_node
    new_node.prev = temp

  def display(self):
    temp = self.head
    elements = []
    while temp:
      elements.append(str(temp.data))
      temp = temp.next
    elements.append("None")
    print(" <-> ".join(elements))

  def insert(self, data, pos):
    new_node = Node(data)
    if pos == 1:
      new_node.next = self.head
      if self.head:
        self.head.prev = new_node
      self.head = new_node
      return

    temp = self.head
    current_pos = 1
    while temp and current_pos < pos - 1:
      temp = temp.next
      current_pos += 1

    if not temp:
      print(f"Error: Position {pos} out of bounds.")
      return

    new_node.next = temp.next
    new_node.prev = temp

    if temp.next:
      temp.next.prev = new_node
    temp.next = new_node

  def delete(self, pos):
    if not self.head:
      print("List is empty.")
      return

    if pos == 1:
      self.head = self.head.next
      if self.head:
        self.head.prev = None
      return

    temp = self.head
    current_pos = 1
    while temp and current_pos < pos:
      temp = temp.next
      current_pos += 1

    if not temp:
      print(f"Error: Position {pos} out of bounds.")
      return

    if temp.next:
      temp.next.prev = temp.prev
    if temp.prev:
      temp.prev.next = temp.next

  def tempreverse(self):
    temp=self.head
    while temp.next:
        temp=temp.next
    while temp:
        print(temp.data,end="->")
        temp=temp.prev

if __name__ == "__main__":
  dll = DoublyLinkedList()

  print("Appending elements:")
  dll.append(10)
  dll.append(20)
  dll.append(30)
  dll.display()  

  print("\nInserting 25 at position 3:")
  dll.insert(25, 3)
  dll.display()  

  print("\nDeleting node at position 2:")
  dll.delete(2)
  dll.display()  

  print("\n In reverse:")
  dll.tempreverse()