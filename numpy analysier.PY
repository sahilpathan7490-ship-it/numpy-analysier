print ("="*60)
print (" "*5 ,"welcome on board of numpy analysier")
print ("="*60)

import numpy as np

class DataAnalytics:

    def __init__(self):
        self.array = None

    # 1. Create Array
    def create_array(self):
        try:
            data = input("Enter elements separated by space: ")
            lst = list(map(int, data.split()))
            self.array = np.array(lst)
            print("Array created:", self.array)
        except:
            print("Invalid input!")

    # 2. Mathematical Operations
    def math_operations(self):
        if self.array is None:
            print("Create array first!")
            return

        print("\n1. Addition\n2. Subtraction\n3. Multiplication\n4. Division")
        choice = int(input("Enter choice: "))
        num = int(input("Enter number: "))

        if choice == 1:
            print("Result:", self.array + num)
        elif choice == 2:
            print("Result:", self.array - num)
        elif choice == 3:
            print("Result:", self.array * num)
        elif choice == 4:
            print("Result:", self.array / num)
        else:
            print("Invalid choice")

    # 3. Combine / Split
    def combine_split(self):
        if self.array is None:
            print("Create array first!")
            return

        print("\n1. Combine\n2. Split")
        choice = int(input("Enter choice: "))

        if choice == 1:
            data = input("Enter second array: ")
            lst = list(map(int, data.split()))
            arr2 = np.array(lst)
            combined = np.concatenate((self.array, arr2))
            print("Combined Array:", combined)

        elif choice == 2:
            parts = int(input("Split into how many parts: "))
            split_arr = np.array_split(self.array, parts)
            print("Split Arrays:", split_arr)

        else:
            print("Invalid choice")

    # 4. Search, Sort, Filter
    def search_sort_filter(self):
        if self.array is None:
            print("Create array first!")
            return

        print("\n1. Search\n2. Sort\n3. Filter (> value)")
        choice = int(input("Enter choice: "))

        if choice == 1:
            val = int(input("Enter value to search: "))
            result = np.where(self.array == val)
            print("Index:", result)

        elif choice == 2:
            print("Sorted Array:", np.sort(self.array))

        elif choice == 3:
            val = int(input("Enter threshold: "))
            print("Filtered Array:", self.array[self.array > val])

        else:
            print("Invalid choice")

    # 5. Statistics
    def statistics(self):
        if self.array is None:
            print("Create array first!")
            return

        print("Sum:", np.sum(self.array))
        print("Mean:", np.mean(self.array))
        print("Median:", np.median(self.array))
        print("Std Dev:", np.std(self.array))
        print("Variance:", np.var(self.array))
        print("Min:", np.min(self.array))
        print("Max:", np.max(self.array))

# Main Menu
def main():
    obj = DataAnalytics()

    while True:
        print("\n=== NumPy Analyzer ===")
        print("1. Create Array")
        print("2. Perform Mathematical Operations")
        print("3. Combine or Split Arrays")
        print("4. Search, Sort, or Filter")
        print("5. Compute Aggregates and Statistics")
        print("6. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            obj.create_array()
        elif choice == 2:
            obj.math_operations()
        elif choice == 3:
            obj.combine_split()
        elif choice == 4:
            obj.search_sort_filter()
        elif choice == 5:
            obj.statistics()
        elif choice == 6:
            print("Exiting program...")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()