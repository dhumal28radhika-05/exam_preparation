'''class Node():
    def __init__(self,pid,Product_name,Product_quantity,price):
        self.pid=pid
        self.Product_name=Product_name
        self.Product_quantity=Product_quantity
        self.price=price
        self.next=None
class LinkedList():
    def __init__(self):
        self.head=None
    def insert(self,pid,Product_name,Product_quantity,price):
        new_node=Node(self)
        if self.head is None:
            new_node=self.head
        else:
            temp=self.head
            while temp.next is not None:
                temp=temp.next
            temp.next=new_node
        print("Inserted Successfully")
    def search(self):
        ppid=int(input("Enter a product id:   "))
        temp=self.head
        while temp is not None:
            if ppid==temp.pid:
                print("product_id",temp.pid)
                print("product_name",temp.Product_name)
                print("product_quantity",temp.Product_quantity)
                print("price",temp.price)
                return
                
            temp=temp.next
        print("product not found")
    def update(self,pid,Product_quantity):
        p_quant=int(input("Enter product quantity:  "))
        ppid=int(input("enter a product id:  "))
        temp=self.head
        while temp is not None:
            if ppid==temp.pid:
                temp.Product_quantity=p_quant
                print("Updated Quantity:  ",p_quant)
            return
        temp=temp.next
    def del_prod(self):
        if self.head is None:
            print("list is empty")
            return
        if self.head.pid==pid:
            self.head=self.head.next
            print("deleted successfully")
        temp=head.next
        if temp.next.pid==pid:
            temp.next=temp.next.next
            print("Deleted successfullly")
            return
        temp=temp.next

    def highest_price(self):

    if self.head is None:
        print("List is empty")
        return

    temp = self.head
    highest = self.head

    while temp is not None:

        if temp.price > highest.price:
            highest = temp

        temp = temp.next

    print("Product with highest price:")
    print("Product ID:", highest.pid)
    print("Product Name:", highest.Product_name)
    print("Price:", highest.price)
    def display(self):

    if self.head is None:
        print("List is empty")
        return

    temp = self.head

    while temp is not None:
        print("Product ID:", temp.pid)
        print("Product Name:", temp.name)
        print("Quantity:", temp.quantity)
        print("Price:", temp.price)

        temp = temp.next
    def low_quantity(self, limit):

    temp = self.head
    found = False

    while temp is not None:

        if temp.quantity < limit:
            print("Product ID:", temp.pid)
            print("Product Name:", temp.name)
            print("Quantity:", temp.quantity)
            print("Price:", temp.price)

            found = True

        temp = temp.next

    if found == False:
        print("No products found below this limit")


            
        

    '''