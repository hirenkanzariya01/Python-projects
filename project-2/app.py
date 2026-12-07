print("Welcome to the Pattern Genration and number Analyzer \n")

while True:
    print("\n Select an Option ")
    print("1. Genrate a Pattern ")
    print("2. Analyze a Range of Number ")
    print("3. Exit ")

    choice = int(input("Enter Your Choice :- "))

    def genrate_pattern():
        print("Choose a Pattern Type")
        print("1. left angled Triangle")
        print("2. Right angled Triangle")
        print("3. Pyramid")

        choice = int(input("Enter Your Choice :- "))
        rows = int(input("Enter Number of rows for the Pattern :- "))

        if choice == 1:
            for i in range(0, rows + 1):
                for j in range(0, i):
                    print("*", end=" ")
                print("")

        elif choice == 2:
            for i in range(0, rows + 1):
                print(" " * (rows - i), "*" * i)

        elif choice == 3:
            for i in range(0, rows + 1):
                print(" " * (rows - i), "*" * (i * 2 + 1))
        else:
            print("Please Provide Valid Choice ")

    def analyze_number():
        start = int(input("enter Starting number :- "))
        end = int(input("enter Ending number :- "))
        sum = 0
        for i in range(start, end + 1):
            sum = sum + i
            if i % 2 == 0:
                print(f"Number {i} is Even ")
            else:
                print(f"Number {i} is odd ")
        print(f"Sum of All Numbers form {start} to {end} :- {sum}")

    if choice == 1:
        genrate_pattern()
    elif choice == 2:
        analyze_number()
    elif choice == 3:
        print("Thank U For visit")
        break
    else:
        print("Provide Valid Choice ")
