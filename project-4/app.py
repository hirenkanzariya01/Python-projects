total_data = 0


def input_data():
    """This function accepts 1D or 2D data from the user."""

    print()
    print("1. 1D Data")
    print("2. 2D Data")
    print()
    choice = int(input("Enter choice: "))
    print()
    if choice == 1:
        print()
        user = input("Enter Data For 1D Array (Saprated by space )")
        data = list(map(int, user.split()))

    elif choice == 2:
        rows = int(input("Enter Number of Rows : "))
        data = []
        for i in range(rows):
            row = input("Enter Row Values (saprated by Space)")
            row = list(map(int, row.split()))
            data.append(row)
    else:
        print("Invalid Choice ")
        return None
    return data


def flatten_data(data):
    """This function converts 2D data into 1D data."""
    result = []
    for row in data:
        if isinstance(row, list):
            for x in row:
                result.append(x)
        else:
            result.append(row)

    return result


def update_total(data):
    """This function updates the global total_data variable."""
    global total_data
    values = flatten_data(data)
    total_data = len(values)


def display_summary(data, *args, **kwargs):
    """This function displays total, minimum, maximum, sum and average."""
    value = flatten_data(data)

    if not value:
        print("No Data Available")
        return
    print()
    print("Total Elements :- ", len(value))
    print("Minimum :", min(value))
    print("Maximum :", max(value))
    print("Sum :", sum(value))
    print("Average :", sum(value) / len(value))
    print("Additional Values : ", args)
    print("Details:", kwargs)
    print()


def factorial(n):
    """This function calculates factorial using recursion."""
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


def filter_value(data):
    """This function filters values according to the threshold."""
    value = flatten_data(data)
    th = int(input("Enter Threashold value to filter out the data below its value :- "))
    result = list(filter(lambda x: x >= th, value))
    print()
    print("Filtered Data  ", result)
    print()


def sortData(data):
    """This function sorts data in ascending or descending order."""

    value = flatten_data(data)
    print()
    print("1. Ascending ")
    print("2. Desending ")
    print()
    choice = int(input("Enter your choice :- "))
    if choice == 1:
        print()
        print("Ascceding :- ", sorted(value))
    elif choice == 2:
        print()
        print("Descdinf :- ", sorted(value, reverse=True))
    else:
        print("Invalid Choice")


def calculate_statistics(data):
    """This function returns minimum, maximum and average values."""
    values = flatten_data(data)
    minimum = min(values)
    maximum = max(values)
    average = sum(values) / len(values)
    return minimum, maximum, average


while True:

    print("Welcome to the Data analyzer")
    print("1. insert Data")
    print("2. Display Summary")
    print("3. Calculate Factorial")
    print("4. Filter Data")
    print("5. Sort Data")
    print("6. Display Dataset Statistics")
    print("7. Exit !")
    print()

    choice = int(input("enter your choice :- "))

    if choice == 1:
        data = input_data()
        if data is not None:
            update_total(data)

    elif choice == 2:
        if data:
            display_summary(data)
    elif choice == 3:
        number = int(input("Enter Number to calculate its factotial :- "))
        print()
        print(f"Factorial of {number} is ", factorial(number))
        print()

    elif choice == 4:
        if data:
            filter_value(data)

    elif choice == 5:
        if data:
            sortData(data)
    elif choice == 6:
        if data:
            minimum, maximum, average = calculate_statistics(data)
            print()
            print("Minimum:", minimum)
            print("Maximum:", maximum)
            print("Average:", average)
            print()
        else:
            print()
            print("Please Isert Data first ")
    elif choice == 7:
        print()
        print("Thank you!")
        break
    else:
        print("Invalid Choice")
