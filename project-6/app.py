import numpy as np


class Dataanalysis:
    def __init__(self):
        print("numpy data analyser ")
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


app = Dataanalysis()
app.create_arr()
app.create_2d_arr()

app.array_slicing()

app.array_2d_slicing()
