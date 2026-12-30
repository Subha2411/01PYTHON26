while True:
    print("\n---CALCULATOR MENU---")
    print("1. Calculate")
    print("2. Quit")

    choice = input("Enter your choice: ")

    if choice == "1":
        n1 = int(input("Enter the first number: "))
        n2 = int(input("Enter the second number: "))
        Ops = input("Enter the operation (+, -, *, /): ")

        if Ops == "+" or Ops == "add":
            print(f"The sum of {n1} and {n2} is: {n1 + n2}")
        elif Ops == "-" or Ops == "subtract":
            print(f"The difference between {n1} and {n2} is: {n1 - n2}")
        elif Ops == "*" or Ops == "multiply":
            print(f"The product of {n1} and {n2} is: {n1 * n2}")
        elif Ops == "/" or Ops == "divide":
            if n2 != 0:
                print(f"The quotient of {n1} and {n2} is: {n1 / n2}")
            else:
                print("Error: Division by zero is not allowed.")
        else:
            print("Invalid operation. Please enter +, -, *, or /.")

    elif choice == "2":
        print(" Calculator Closed!")
        break
    else:
        print("Invalid choice. Please enter 1 or 2.")
