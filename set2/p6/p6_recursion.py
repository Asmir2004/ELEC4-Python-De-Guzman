# NAME: YASMIEN GUILLERMO DE GUZMAN
# SECTION: IV-BSIT-B
# ACTIVITY: P6 - RECURSION TOOLKIT
# DATE: DECEMBER 4, 2026


# I created a factorial func using recursion
# This func calculates the factorial of a given number
# Base cases: When n is 0 or 1, the func returns 1
# Recursive call: The function calls itself with n-1
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

# I created a fibonacci func using recursion
# This func calculates the fibo num at position n
# Base cases: When n is 0, it returns 0, when n is 1, it returns 1
# Recursive call: The func calls itself with n-1 and n-2, then adds the two results
def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else: 
        return fibonacci(n - 1) + fibonacci(n - 2)

# I created a sum_numbers func using recursion
# This func calculates the sum from 1 up to the given number
# Base case: When n reaches 0, the func returns 0
# Recursive call: The func calls itself with n-1
def sum_numbers(n):
    if n == 0:
        return 0
    else:
        return n + sum_numbers(n - 1)

# I created a search func using recursion
# This func searches for a target value inside a list
# Base cases: When the list is empty, it returns False, when the target is found, it returns True
# Recursive call: The func calls itself using items[1:] to search the remaining items
def search(items, target):
    if len(items) == 0:
        return False
    elif items[0] == target:
        return True 
    else:
        return search(items[1:], target)

# I created a display_fibonacci func to display the fibonacci sequence based on the num of terms.
def display_fibonacci(n):
    print("Fibonacci Sequence: ")

    for i in range(n):
        print(fibonacci(i), end=" ")

    print()

# I created the main func to control the entire proram
def main():
#  I used while to continuously display the menu
    while True:
        print("\n===== RECURSION TOOLKIT =====")
        print("1. Factorial")
        print("2. Fibonacci")
        print("3. Sum of Numbers")
        print("4. Search in List")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            try:
                number = int(input("Enter a number: "))

                if number < 0:
                    print("Please enter a non-negative number.")
                else:
                    print("Factorial:", factorial(number))

            except ValueError:
                print("Invalid input! Please enter a whole number.")
        
        elif choice == "2":
            try:
                number = int(input("Enter the number of terms: "))

                if number < 0:
                    print("Please enter a non-negative number.")
                else:
                    display_fibonacci(number)

                    if number == 0:
                        print("No Fibonacci terms to display")
                    else:
# This diplays the Nth Fibonacci num using 0 based indexing
                        print("Nth Fibonacci Number:", fibonacci(number - 1))
            except ValueError:
                print("Invalid input! Please enter a whole number.")

        elif choice == "3":
            try:
                number = int(input("Enter a number: "))

                if number < 0:
                    print("Please enter a non-negative number.")
                else:
                    print("Sum:", sum_numbers(number))
# I used ValueError to handle invalid input
            except ValueError:
                print("Invalid input! Please enter a whole number.")
                

        elif choice == "4":
# I used split() to separate the input into individual list items. 
            items = input("Enter numbers separated by spaces: ").split()
            target = input("Enter the number to search: ")

            print("List: ", items)

            if search(items, target):
                print("Target found!")

            else:
                print("Target not found.")

        elif choice == "5":
            print("Thank you for using Recursion Toolkit!")
            break

        else:
            print("Invalid choice! Please try again.")

# I called main() to start and execute the entire program
main()

