def input_data():
    print("1. 1D Data")
    print("2. 2D Data")
    choice = int(input("Enter choice: "))
    if choice == 1:
        data = input("Enter Data For 1D Array (Saprated by space )")
    elif choice == 2:
        rows = int(input("Enter Number of Rows : "))
        data = []
        for i in range(rows):
            row = int(input("Enter Row Values (saprated by Space)"))
            print(list(row.split()))


print("Welcome to the Data analyzer")
print("1. insert Data")
print("2. Display Summary")
print("3. Calculate Factorial")
print("4. Filter Data")
print("5. Sort Data")
print("6. Display Dataset Statistics")
print("Exit !")

choice = int(input("enter your choice :- "))

if choice == 1:
    input_data()
