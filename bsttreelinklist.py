
class Node:
    def __init__(self, score):
        self.score = score
        self.left = None
        self.right = None


class BST:

    def __init__(self):
        self.root = None

    # INSERT a score
    def insert(self, score):
        new_node = Node(score)

        if self.root is None:
            self.root = new_node
            return

        temp = self.root

        while True:
            if score < temp.score:

                if temp.left is None:
                    temp.left = new_node
                    break
                else:
                    temp = temp.left

            elif score > temp.score:

                if temp.right is None:
                    temp.right = new_node
                    break
                else:
                    temp = temp.right

            else:
                print("Duplicate score not allowed")
                break

    # DISPLAY scores in ascending order
    def inorder(self, root):
        if root is not None:
            self.inorder(root.left)
            print(root.score, end=" ")
            self.inorder(root.right)

    # FIND LOWEST SCORE
    def lowest(self):
        if self.root is None:
            print("BST is empty")
            return

        temp = self.root

        while temp.left is not None:
            temp = temp.left

        print("Lowest Score:", temp.score)

    # FIND HIGHEST SCORE
    def highest(self):
        if self.root is None:
            print("BST is empty")
            return

        temp = self.root

        while temp.right is not None:
            temp = temp.right

        print("Highest Score:", temp.score)

    # COUNT STUDENTS SCORING ABOVE 50
    def count_above_50(self, root):
        if root is None:
            return 0

        count = 0

        if root.score > 50:
            count = 1

        count = count + self.count_above_50(root.left)
        count = count + self.count_above_50(root.right)

        return count

    # SEARCH A SCORE
    def search(self, score):
        temp = self.root

        while temp is not None:

            if temp.score == score:
                print("Score found")
                return

            elif score < temp.score:
                temp = temp.left

            else:
                temp = temp.right

        print("Score not found")

    # FIND MINIMUM NODE
    def min_value(self, root):
        temp = root

        while temp.left is not None:
            temp = temp.left

        return temp

    # DELETE A SCORE
    def delete(self, root, score):

        if root is None:
            return root

        if score < root.score:
            root.left = self.delete(root.left, score)

        elif score > root.score:
            root.right = self.delete(root.right, score)

        else:

            # Case 1: No left child
            if root.left is None:
                return root.right

            # Case 2: No right child
            elif root.right is None:
                return root.left

            # Case 3: Two children
            temp = self.min_value(root.right)

            root.score = temp.score

            root.right = self.delete(root.right, temp.score)

        return root

    # CALCULATE AVERAGE
    def calculate_average(self, root):

        if root is None:
            return 0, 0

        left_sum, left_count = self.calculate_average(root.left)

        right_sum, right_count = self.calculate_average(root.right)

        total = root.score + left_sum + right_sum

        count = 1 + left_count + right_count

        return total, count


# MAIN PROGRAM
b = BST()

scores = [45, 78, 32, 89, 56, 92,
          67, 34, 85, 73, 61, 98]

# Insert all scores
for score in scores:
    b.insert(score)

while True:

    print("\n--- Examination Result Management ---")
    print("1. Insert Score")
    print("2. Display Scores")
    print("3. Lowest Score")
    print("4. Highest Score")
    print("5. Count Scores Above 50")
    print("6. Search Score")
    print("7. Delete Score 67")
    print("8. Calculate Average")
    print("9. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        score = int(input("Enter score: "))
        b.insert(score)

    elif choice == 2:
        print("Scores in Ascending Order:")
        b.inorder(b.root)
        print()

    elif choice == 3:
        b.lowest()

    elif choice == 4:
        b.highest()

    elif choice == 5:
        print("Students scoring above 50:",
              b.count_above_50(b.root))

    elif choice == 6:
        score = int(input("Enter score to search: "))
        b.search(score)

    elif choice == 7:
        b.root = b.delete(b.root, 67)
        print("Score 67 deleted successfully")

    elif choice == 8:
        total, count = b.calculate_average(b.root)

        if count == 0:
            print("BST is empty")
        else:
            print("Average Score:", round(total / count, 2))

    elif choice == 9:
        print("Exiting...")
        break

    else:
        print("Invalid choice")
