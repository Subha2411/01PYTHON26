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
    print("Invalid operation, Please enter +, -, *, or /.")
