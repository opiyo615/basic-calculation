#Ask user for the first number

first_number = float(input("Enter the first number: "))

#Ask user for the second number

second_number = float(input("Enter the second number: "))

#Ask user for the operation 

operation = input("Enter the operation (+, -, *, /): ")

#perform the calculation 
if operation == '+':
    result = first_number + second_number
    print(f"{num1} +  {num2} = {result}")

elif operation == '-':
    result = first_number - second_number
    print(f"{first_number} - {second_number} = {result}")

elif operation == '*':
    result = first_number * second_number
    print(f"{first_number} * {second_number} = {result}")

elif operation == '/':
    if second_number != 0:
        result = first_number / second_number
        print(f"{first_number} / {second_number} = {result}")
    else:
        print("Error: Division by zero is not allowed.")

else:
    print("Error: Invalid operation. Please enter +, -, *, or /.")

