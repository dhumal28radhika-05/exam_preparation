
class PriorityQueue:

    def __init__(self):
        self.queue = []

    def enqueue(self, data, priority):
        self.queue.append((data, priority))
        print(data, "inserted successfully")

    def dequeue(self):
        if len(self.queue) == 0:
            print("Priority Queue is Empty")
        else:
            highest = 0

            for i in range(len(self.queue)):
                if self.queue[i][1] < self.queue[highest][1]:
                    highest = i

            item = self.queue.pop(highest)
            print("Deleted Element:", item[0])

    def display(self):
        if len(self.queue) == 0:
            print("Priority Queue is Empty")
        else:
            print("Priority Queue Elements:")
            for item in self.queue:
                print("Data:", item[0], "Priority:", item[1])


pq = PriorityQueue()

while True:
    print("\n1. Enqueue")
    print("2. Dequeue")
    print("3. Display")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        data = int(input("Enter data: "))
        priority = int(input("Enter priority: "))
        pq.enqueue(data, priority)

    elif choice == 2:
        pq.dequeue()

    elif choice == 3:
        pq.display()

    elif choice == 4:
        print("Exiting...")
        break

    else:
        print("Invalid Choice")
