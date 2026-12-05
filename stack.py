
class Node:
    def __init__(self, ticket_id):
        self.ticket_id = ticket_id
        self.next = None


class Stack:
    def __init__(self):
        self.top = None

    # PUSH - Book a new ticket
    def push(self):
        ticket_id = int(input("Enter Ticket ID: "))

        new_node = Node(ticket_id)

        new_node.next = self.top
        self.top = new_node

        print("Ticket booked successfully!")

    # POP - Cancel the latest booked ticket
    def pop(self):
        if self.top is None:
            print("Stack is empty")
        else:
            cancelled = self.top.ticket_id
            self.top = self.top.next

            print("Cancelled Ticket ID:", cancelled)

    # DISPLAY - Display all booked tickets
    def display(self):
        if self.top is None:
            print("Stack is empty")
        else:
            temp = self.top

            print("Booked Ticket IDs:")

            while temp is not None:
                print(temp.ticket_id)
                temp = temp.next

    # SEARCH - Search for a ticket
    def search(self):
        ticket_id = int(input("Enter Ticket ID to search: "))

        temp = self.top

        while temp is not None:
            if temp.ticket_id == ticket_id:
                print("Ticket found")
                return

            temp = temp.next

        print("Ticket not found")

    # COUNT - Count total booked tickets
    def count(self):
        count = 0
        temp = self.top

        while temp is not None:
            count = count + 1
            temp = temp.next

        print("Total Booked Tickets:", count)


# MAIN PROGRAM
s = Stack()

while True:
    print("\n--- Railway Reservation System ---")
    print("1. Book Ticket (PUSH)")
    print("2. Display Tickets")
    print("3. Cancel Ticket (POP)")
    print("4. Search Ticket")
    print("5. Count Tickets")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        s.push()

    elif choice == 2:
        s.display()

    elif choice == 3:
        s.pop()

    elif choice == 4:
        s.search()

    elif choice == 5:
        s.count()

    elif choice == 6:
        print("Exiting...")
        break

    else:
        print("Invalid choice")
 