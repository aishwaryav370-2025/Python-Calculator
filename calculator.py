# Python calculator.py

# Addition 
def add(a, b):
    return a + b

# Subtraction
def subtract(a, b):
    return a - b 

# Multiplication 
def multiply(a, b):
    return a * b

# Division 
def divide(a, b):
    if b == 0:
        return "Error! cannot divide by zero."
    return a / b

# Main calculator program 
while True:
    
    print("\n==== PYTHON CALCULATOR ====")
    
    print("1. Addition (+)")
    print("2. Substraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Exit")
    
    choice = input("Enter your choice (1-5): ")
    
    if choice == '5':
        print("Thank you for using the calculator!")
        break 
    
    if choice not in ['1', '2', '3', '4']:
        print("Invalid choice! Please try again.")
        continue 
    
    try: 
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        
        if choice == '1':
            result = add(num1, num2)
            
        elif choice == '2':
            result = subtract(num1, num2)
            
        elif choice == '3':
            result = multiply(num1, num2)
            
        elif choice == '4':
            result = divide(num1, num2)
            
        print("Result:", result)
        
    except ValueError:
        print("Invalid input: please enter numbers only.")
    