
# Node class to store patient details
class Node:
    def __init__(self, pid, name, priority):
        self.pid = pid
        self.name = name
        self.priority = priority
        self.next = None


# Priority Queue class
class PriorityQueue:
    def __init__(self):
        self.front = None

    # Add a patient according to priority
    def enqueue(self, pid, name, priority):
        newnode = Node(pid, name, priority)

        # If queue is empty or new patient has higher priority
        if self.front is None or priority < self.front.priority:
            newnode.next = self.front
            self.front = newnode

        else:
            temp = self.front

            # Find the correct position according to priority
            while temp.next is not None and temp.next.priority <= priority:
                temp = temp.next

            # Insert the new node at that position
            newnode.next = temp.next
            temp.next = newnode

        print("Patient added successfully!")


    # Display the next patient to be treated
    def peek(self):
        if self.front is None:
            print("Queue is empty")
        else:
            print("Next patient to be treated:")
            print("Patient ID:", self.front.pid)
            print("Patient Name:", self.front.name)
            print("Priority:", self.front.priority)


    # Display all patients
    def display(self):
        if self.front is None:
            print("Queue is empty")
        else:
            temp = self.front
            print("Patient List:")

            while temp is not None:
                print(temp.pid, temp.name, temp.priority)
                temp = temp.next


    # Remove the highest priority patient
    def dequeue(self):
        if self.front is None:
            print("Queue is empty")
        else:
            print("Treated patient:", self.front.name)
            self.front = self.front.next


# Main program
pq = PriorityQueue()

while True:
    print("\n1. Add Patient")
    print("2. Display Next Patient")
    print("3. Display All Patients")
    print("4. Treat Patient")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        pid = int(input("Enter Patient ID: "))
        name = input("Enter Patient Name: ")
        priority = int(input("Enter Priority (1-Critical, 2-Serious, 3-Normal): "))
        pq.enqueue(pid, name, priority)

    elif choice == 2:
        pq.peek()

    elif choice == 3:
        pq.display()

    elif choice == 4:
        pq.dequeue()

    elif choice == 5:
        print("Exiting...")
        break

    else:
        print("Invalid choice")
