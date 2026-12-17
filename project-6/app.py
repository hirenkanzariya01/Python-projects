import numpy as np

class Dataanalysis:
    def __init__(self):
        print("numpy data analyzer! ")
        self.arr = None

    def create_arr(self):
        numbers = input("Enter array elements sprade by space ")
        numbers = list(map(float, numbers.split()))
        self.arr = np.array(numbers)
        print("Your 1D array - ", self.arr)

    def array_info(self):
        if self.arr is None:
            print("Please Create an array.")
            return
        print("==== Array Informations ====")
        print("Array :- ", self.arr)
        print("Dimentions :- ", self.arr.ndim)
        print("total Elements :- ", self.arr.size)
        print("Data Type :- ", self.arr.dtype)
        print("Shape :- ", self.arr.shape)
        print("Memory :- ", self.arr.nbytes, "bytes")

    def create_2d_arr(self):
        rows = int(input("Enter Numbers of Rows :- "))
        columns = int(input("Enter Numbers of Columns :- "))
        data = []
        for i in range(rows):
            values = input(f"Enter Row {i + 1} :- ")
            numbers = list(map(float, values.split()))

            if len(numbers) != columns:
                print("Please Enter Exactly", columns, "values")
                return
            data.append(numbers)
            self.arr = np.array(data)
        print("Your 2D Array :- ", self.arr)

    def create_3D_arr(self):
        layers = int(input("Enter number of layers :- "))
        rows = int(input("Enter number of rows:- "))
        cols = int(input("Enter number of columns :- "))
        data = []

        for i in range(layers):
            layers = []
            print(f"Layer {i + 1}")

            for j in range(rows):
                value = input(f"Enter Row {j + 1} : ")
                number = list(map(float, value.split()))
                if len(number) != cols:
                    print("Please Enter Exactly ", cols, " value")
                    return
                layers.append(number)
            data.append(layers)
        self.arr = np.array(data)
        print("your 3D Array :- ", self.arr)

    def array_indexing(self):
        if self.arr is None:
            print("Please Create Array First. ")
            return
        print(" === Array Indexing  === ")
        print("Current Array : ")
        print(self.arr)

        index = int(input("\nEnter index: "))
        try:
            print("Element:", self.arr[index])
        except IndexError:
            print("Invalid index!")

    def array_2D_indexing(self):
        if self.arr is None:
            print("Please create an array first.")
            return

        if self.arr.ndim != 2:
            print("Please create a 2D array first.")
            return

        print("\nCurrent Array:- ")
        print(self.arr)

        row = int(input("Enter row index :- "))
        col = int(input("Enter column index :- "))

        try:
            print("Element:- ", self.arr[row, col])
        except IndexError:
            print("Invalid index")

    def array_slicing(self):
        if self.arr is None:
            print("Please create an array first.")
            return

        print()
        print("===== ARRAY SLICING =====")
        print("Current Array:")
        print(self.arr)

        start = int(input("Enter starting index: "))
        end = int(input("Enter ending index: "))
        print()
        print("Sliced Array :-")
        print(self.arr[start:end])

    def array_2d_slicing(self):
        if self.arr is None:
            print("Please create an array first.")
            return

        if self.arr.ndim != 2:
            print("Please create a 2D array first.")
            return

        print("\nCurrent Array:")
        print(self.arr)

        row_start = int(input("Enter starting row:- "))
        row_end = int(input("Enter ending row :- "))
        col_start = int(input("Enter starting column :- "))
        col_end = int(input("Enter ending column :- "))
        print()
        print("Sliced Array:")
        print(self.arr[row_start:row_end, col_start:col_end])

    # Mathematical Operations
    def mathematical_operations(self):
        print()
        print("===== MATHEMATICAL OPERATIONS =====")
        arr1 = np.array(list(map(float, input("Enter first array:- ").split())))
        arr2 = np.array(list(map(float, input("Enter second array:- ").split())))

        if arr1.shape != arr2.shape:
            print("Error: Both arrays must have the same shape.")
            return

        print("\nAddition :-", arr1 + arr2)
        print("Subtraction:- ", arr1 - arr2)
        print("Multiplication :-", arr1 * arr2)

        if np.any(arr2 == 0):
            print("Cannot divide by zero.")
        else:
            print("Division:- ", arr1 / arr2)

    def combine_split_arrays(self):
        arr1 = self.arr
        arr2 = np.array(list(map(float, input("Enter second array: ").split())))
        print("Original array :-")
        print(arr1)
        print("Second Array :- ")
        print(arr2)

        print("\nConcatenate")
        print(np.concatenate((arr1, arr2)))

        print("\nVertical Stack")
        print(np.vstack((arr1, arr2)))
        print("\nHorizontal Stack")
        print(np.hstack((arr1, arr2)))
        print("\n=== ARRAY SPLITTING ====")
        arr = np.concatenate((arr1, arr2))
        parts = int(input("Enter number of parts: "))
        if parts <= 0 or arr.size % parts != 0:
            print("Array cannot be divided into equal part.")
            return

        result = np.split(arr, parts)

        print("\nSplit Array")

        for i, part in enumerate(result):
            print(f"Part {i + 1} --", part)

    def search_sort_filter(self):
        arr = self.arr
        while True:

            print("\n===== SEARCH, SORT AND FILTER =====")
            print("Choose an option:")
            print("1. Search a value")
            print("2. Sort the array")
            print("3. Filter values")
            choice = int(input("Enter your choice: "))
            if choice == 1:
                value = int(input("Enter value to search: "))
                positions = np.argwhere(arr == value)
                if len(positions) > 0:
                    print("Value found at positions:")
                    print(positions)
                else:
                    print("Value not found.")

            elif choice == 2:
                print("\nOriginal Array:")
                print(arr)
                print("\nSorted Array:")
                print(np.sort(arr, axis=1))

            elif choice == 3:
                value = int(input("Enter filter value: "))
                print("\nFiltered Values:")
                print(arr[arr > value])

            else:
                print("Invalid choice!")

    def statistical_operations(self):
        print("\n===== STATISTICAL OPERATIONS =====")
        print("1. Sum")
        print("2. Mean")
        print("3. Median")
        print("4. Standard Deviation")
        print("5. Variance")

        choice = int(input("\nEnter your choice: "))

        if choice == 1:
            print("Sum:", np.sum(self.arr))

        elif choice == 2:
            print("Mean:", np.mean(self.arr))

        elif choice == 3:
            print("Median:", np.median(self.arr))

        elif choice == 4:
            print("Standard Deviation:", np.std(self.arr))

        elif choice == 5:
            print("Variance:", np.var(self.arr))

        else:
            print("Invalid choice")


app = Dataanalysis()

while True:
    print("\nWelcome to the NumPy Analyzer!")
    print("====================================")
    print("Choose an option:")
    print("1. Create a Numpy Array")
    print("2. Perform Mathematical Operations")
    print("3. Combine or Split Arrays")
    print("4. Search, Sort, or Filter Arrays")
    print("5. Compute Aggregates and Statistics")
    print("6. Array Info")
    print("7. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        print("\nSelect the type of array to create:")
        print("1. 1D Array")
        print("2. 2D Array")
        print("3. 3D Array")
        arr_choice = int(input("Enter your choice: "))

        if arr_choice == 1:
            app.create_arr()
        elif arr_choice == 2:
            app.create_2d_arr()
        elif arr_choice == 3:
            app.create_3D_arr()
        else:
            print("Invalid choice!")
            continue

        while True:
            print("\nChoose an operation:")
            print("1. Indexing")
            print("2. Slicing")
            print("3. Go Back")
            op_choice = int(input("Enter your choice: "))

            if op_choice == 1:
                if app.arr is not None and app.arr.ndim == 2:
                    app.array_2D_indexing()
                else:
                    app.array_indexing()
            elif op_choice == 2:
                if app.arr is not None and app.arr.ndim == 2:
                    app.array_2d_slicing()
                else:
                    app.array_slicing()
            elif op_choice == 3:
                break
            else:
                print("Invalid choice!")

    elif choice == 2:
        app.mathematical_operations()

    elif choice == 3:
        app.combine_split_arrays()

    elif choice == 4:
        app.search_sort_filter()

    elif choice == 5:
        app.statistical_operations()

    elif choice == 6:
        app.array_info()

    elif choice == 7:
        print("\nThank you for using the NumPy analyzer!.")
        break

    else:
        print("Invalid choice")
