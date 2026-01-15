
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Cannot divide by zero!"
    return a / b

while True:
    print("----------------------")
    print("Choose an operation:")
    print("1 - Add")
    print("2 - Subtract")
    print("3 - Multiply")
    print("4 - Divide")
    print("5 - Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == '5':
        print("Goodbye!")
        break 

    if choice not in ['1', '2', '3', '4']:
        print("Invalid choice, please try again.")
        continue  

    num1 = input("Enter first number: ")
    num2 = input("Enter second number: ")
    try:
        num1 = float(num1)
        num2 = float(num2)
    except:
        print("Oops! Please enter valid numbers.")
        continue  
    if choice == '1':
        print("Result:", add(num1, num2))
    elif choice == '2':
        print("Result:", subtract(num1, num2))
    elif choice == '3':
        print("Result:", multiply(num1, num2))
    elif choice == '4':
        print("Result:", divide(num1, num2))