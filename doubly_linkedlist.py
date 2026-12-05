
# Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


# Doubly Linked List class
class DoublyLinkedList:
    def __init__(self):
        self.head = None

    # Insert at beginning
    def insert_beginning(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node

        print("Node inserted at beginning")

    # Insert at end
    def insert_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
        else:
            temp = self.head

            while temp.next is not None:
                temp = temp.next

            temp.next = new_node
            new_node.prev = temp

        print("Node inserted at end")

    # Delete a node
    def delete(self, data):
        if self.head is None:
            print("List is empty")
            return

        temp = self.head

        # If first node is to be deleted
        if temp.data == data:
            self.head = temp.next

            if self.head is not None:
                self.head.prev = None

            print("Node deleted")
            return

        # Search for the node
        while temp is not None and temp.data != data:
            temp = temp.next

        if temp is None:
            print("Node not found")
            return

        # Connect previous and next nodes
        if temp.prev is not None:
            temp.prev.next = temp.next

        if temp.next is not None:
            temp.next.prev = temp.prev

        print("Node deleted")

    # Display forward
    def display_forward(self):
        if self.head is None:
            print("List is empty")
            return

        temp = self.head

        print("Forward:", end=" ")

        while temp is not None:
            print(temp.data, end=" <-> ")
            temp = temp.next

        print("None")

    # Display backward
    def display_backward(self):
        if self.head is None:
            print("List is empty")
            return

        temp = self.head

        # Move to the last node
        while temp.next is not None:
            temp = temp.next

        print("Backward:", end=" ")

        while temp is not None:
            print(temp.data, end=" <-> ")
            temp = temp.prev

        print("None")


# Main program
dll = DoublyLinkedList()

while True:
    print("\n--- DOUBLY LINKED LIST ---")
    print("1. Insert at Beginning")
    print("2. Insert at End")
    print("3. Delete Node")
    print("4. Display Forward")
    print("5. Display Backward")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        data = int(input("Enter data: "))
        dll.insert_beginning(data)

    elif choice == 2:
        data = int(input("Enter data: "))
        dll.insert_end(data)

    elif choice == 3:
        data = int(input("Enter data to delete: "))
        dll.delete(data)

    elif choice == 4:
        dll.display_forward()

    elif choice == 5:
        dll.display_backward()

    elif choice == 6:
        print("Exiting program")
        break

    else:
        print("Invalid choice")
