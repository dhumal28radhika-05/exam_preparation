
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Stack:
    def __init__(self):
        self.top = None

    def push(self, data):
        newnode = Node(data)
        newnode.next = self.top
        self.top = newnode
        print(data, "inserted")

    def pop(self):
        if self.top is None:
            print("Stack Underflow")
        else:
            temp = self.top
            print("Deleted element:", temp.data)
            self.top = self.top.next

    def display(self):
        if self.top is None:
            print("Stack is empty")
        else:
            temp = self.top
            while temp is not None:
                print(temp.data)
                temp = temp.next


s = Stack()

while True:
    print("\n1. Push")
    print("2. Pop")
    print("3. Display")
    print("4. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        n = int(input("Enter element: "))
        s.push(n)

    elif ch == 2:
        s.pop()

    elif ch == 3:
        s.display()

    elif ch == 4:
        break

    else:
        print("Invalid choice")
