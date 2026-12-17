persons = []
employees = []
managers = []


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


class Employee(Person):
    def __init__(self, name, age, emp_id, salary):
        super().__init__(name, age)

        self.__emp_id = emp_id
        self.__salary = float(salary)

    def get_employee_id(self):
        return self.__emp_id

    def get_salary(self):
        return self.__salary

    def set_salary(self, salary):
        self.__salary = float(salary)

    def display(self):
        super().display()
        print("Employee ID:", self.__emp_id)
        print("Salary: $", self.__salary)

    def __lt__(self, other):
        return self.__salary < other.get_salary()

    def __gt__(self, other):
        return self.__salary > other.get_salary()

    def __eq__(self, other):
        return self.__salary == other.get_salary()


class Manager(Employee):
    def __init__(self, name, age, emp_id, salary, department):
        super().__init__(name, age, emp_id, salary)
        self.department = department

    def display(self):
        super().display()
        print("Department:- ", self.department)


while True:

    print("\n===== Employee Management System =====")
    print("1. Create Person")
    print("2. Create Employee")
    print("3. Create Manager")
    print("4. Show Details")
    print("5. Compare Salaries")
    print("6. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))

        p = Person(name, age)
        persons.append(p)

        print("Person created successfully")

    elif choice == "2":
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        emp_id = input("Enter Employee ID: ")
        salary = float(input("Enter Salary: "))

        e = Employee(name, age, emp_id, salary)
        employees.append(e)

        print("Employee created successfully")

    elif choice == "3":
        name = input("Enter Name:- ")
        age = int(input("Enter Age:- "))
        emp_id = input("Enter Employee ID:- ")
        salary = float(input("Enter Salary:- "))
        department = input("Enter Department:- ")

        m = Manager(name, age, emp_id, salary, department)
        managers.append(m)

        print("Manager created successfully.")

    elif choice == "4":
        print()
        print("1. Person")
        print("2. Employee")
        print("3. Manager")

        sub_choice = input("Enter your choice: ")

        if sub_choice == "1":
            for p in persons:
                print("\n---Person Details---")
                p.display()

        elif sub_choice == "2":

            for e in employees:
                print("\n----Employee Details----")
                e.display()

        elif sub_choice == "3":

            for m in managers:
                print("\n----Manager Details----")
                m.display()

        else:
            print("Invalid choice")

    elif choice == "5":
        id1 = input("Enter first Employee ID -  ")
        id2 = input("Enter second Employee ID -  ")

        all_staff = employees + managers
        staff1 = None
        staff2 = None

        for s in all_staff:
            if s.get_employee_id() == id1:
                staff1 = s
            if s.get_employee_id() == id2:
                staff2 = s

        if staff1 is not None and staff2 is not None:
            if isinstance(staff1, Manager):
                role1 = "Manager"
            else:
                role1 = "Employee"

            if isinstance(staff2, Manager):
                role2 = "Manager"
            else:
                role2 = "Employee"
            print("\nSalary Comparison:")

            if staff1 < staff2:
                print(staff1.name, "has a lower salary than ", staff2.name)
            elif staff1 > staff2:
                print(staff1.name, "has a higher salary than ", staff2.name)
            else:
                print(staff1.name, " and ", staff2.name, "have the same salary.")

        else:
            print("Employee ID not found")

    elif choice == "6":
        print("Exiting the system....")
        print("Goodbye")
        break

    else:
        print("Invalid choice")
