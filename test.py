total_data = 0


# 1. Input Data
def input_data():
    print("1. 1D Data")
    print("2. 2D Data")

    choice = int(input("Enter choice: "))

    if choice == 1:
        data = list(map(int, input("Enter numbers: ").split()))

    elif choice == 2:
        rows = int(input("Enter number of rows: "))
        data = []

        for i in range(rows):
            row = list(map(int, input("Enter row values: ").split()))
            data.append(row)

    else:
        print("Invalid choice")
        return None

    return data


# Convert 2D list into 1D list
def flatten_data(data):
    if isinstance(data[0], list):
        result = []
        for row in data:
            result.extend(row)
        return result

    return data


# 2. Display Summary
def display_summary(data):
    values = flatten_data(data)

    print("Total Elements:", len(values))
    print("Minimum:", min(values))
    print("Maximum:", max(values))
    print("Sum:", sum(values))
    print("Average:", sum(values) / len(values))


# 3. Find Duplicate Values
def find_duplicates(data):
    values = flatten_data(data)
    duplicates = []

    for num in values:
        if values.count(num) > 1 and num not in duplicates:
            duplicates.append(num)

    print("Duplicate Values:", duplicates)


# 4. Using *args and **kwargs
def display_data(*args, **kwargs):
    print("Data:", args)
    print("Details:", kwargs)


# 5. Factorial using Recursion
def factorial(n):
    if n <= 1:
        return 1

    return n * factorial(n - 1)


# 6. Filter Data using Lambda
def filter_data(data, limit):
    values = flatten_data(data)

    result = list(filter(lambda x: x >= limit, values))
    print("Filtered Data:", result)


# 7. Square Numbers using Map
def square_data(data):
    values = flatten_data(data)

    result = list(map(lambda x: x**2, values))
    print("Squared Data:", result)


# 8. Update Global Variable
def update_total(data):
    global total_data

    values = flatten_data(data)
    total_data = len(values)


# 9. Return Multiple Values
def calculate_statistics(data):
    values = flatten_data(data)

    minimum = min(values)
    maximum = max(values)
    average = sum(values) / len(values)

    return minimum, maximum, average


# 10. Sorting Data
def sort_data(data):
    values = flatten_data(data)

    print("Ascending:", sorted(values))
    print("Descending:", sorted(values, reverse=True))

    values.sort()
    print("Using sort():", values)


# Main Program
data = []

while True:
    print("\n===== DATA ANALYZER =====")
    print("1. Input Data")
    print("2. Display Summary")
    print("3. Find Duplicates")
    print("4. Calculate Factorial")
    print("5. Filter Data")
    print("6. Square Data")
    print("7. Sort Data")
    print("8. Display Statistics")
    print("9. Display Total Values")
    print("10. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        data = input_data()

        if data is not None:
            update_total(data)

    elif choice == 2:
        if data:
            display_summary(data)
            display_data(*flatten_data(data), type="Numeric Data")
        else:
            print("Please enter data first.")

    elif choice == 3:
        if data:
            find_duplicates(data)
        else:
            print("Please enter data first.")

    elif choice == 4:
        n = int(input("Enter number: "))
        print("Factorial:", factorial(n))

    elif choice == 5:
        if data:
            limit = int(input("Enter threshold: "))
            filter_data(data, limit)
        else:
            print("Please enter data first.")

    elif choice == 6:
        if data:
            square_data(data)
        else:
            print("Please enter data first.")

    elif choice == 7:
        if data:
            sort_data(data)
        else:
            print("Please enter data first.")

    elif choice == 8:
        if data:
            minimum, maximum, average = calculate_statistics(data)

            print("Minimum:", minimum)
            print("Maximum:", maximum)
            print("Average:", average)
        else:
            print("Please enter data first.")

    elif choice == 9:
        print("Total Values:", total_data)

    elif choice == 10:
        print("Thank you!")
        break

    else:
        print("Invalid Choice")
