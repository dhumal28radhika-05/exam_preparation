
class Node:
    def __init__(self, score):
        self.score = score
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    # INSERT - Insert a score into BST
    def insert(self, root, score):
        if root is None:
            return Node(score)

        if score < root.score:
            root.left = self.insert(root.left, score)

        elif score > root.score:
            root.right = self.insert(root.right, score)

        return root

    # DISPLAY - Inorder traversal (Ascending order)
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

    # SEARCH FOR A PARTICULAR SCORE
    def search(self, root, score):
        if root is None:
            return False

        if root.score == score:
            return True

        elif score < root.score:
            return self.search(root.left, score)

        else:
            return self.search(root.right, score)

    # FIND MINIMUM NODE IN RIGHT SUBTREE
    def min_value(self, root):
        temp = root

        while temp.left is not None:
            temp = temp.left

        return temp

    # DELETE A NODE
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

    # FIND AVERAGE OF ALL SCORES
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

scores = [45, 78, 32, 89, 56, 92, 67, 34, 85, 73, 61, 98]

# Insert all scores
for score in scores:
    b.root = b.insert(b.root, score)

while True:
    print("\n--- Online Examination Result Management ---")
    print("1. Insert Score")
    print("2. Display Scores in Ascending Order")
    print("3. Find Lowest Score")
    print("4. Find Highest Score")
    print("5. Count Students Scoring Above 50")
    print("6. Search Score")
    print("7. Delete Score 67")
    print("8. Find Average Score")
    print("9. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        score = int(input("Enter score: "))
        b.root = b.insert(b.root, score)
        print("Score inserted successfully")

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

        if b.search(b.root, score):
            print("Score found")
        else:
            print("Score not found")

    elif choice == 7:
        b.root = b.delete(b.root, 67)
        print("Score 67 deleted successfully")

    elif choice == 8:
        total, count = b.calculate_average(b.root)

        if count == 0:
            print("BST is empty")
        else:
            average = total / count
            print("Average Score:", round(average, 2))

    elif choice == 9:
        print("Exiting...")
        break

    else:
        print("Invalid choice")
 