def get_number(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Please enter a valid number.")
def add(a, b):
    return a + b

def subtract(a,b):
    return a-b
def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b
def km_to_miles(km):
    return km * 0.621371
def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32
while True:
    print("\n---Calculator & Converter---")
    print("1.Arithmetic")
    print("2.Unit Conversion")
    print("3.Quit")
    choice = input("Enter choice (1-3):")
    if choice == "1":
        a = get_number("First number: ")
        b = get_number("Second number: ")
        op = input("Operator (+, -, *, /): ")
        while op not in ["+", "-", "*", "/"]:
            op = input("Invalid. Enter +, -, * or /: ")
        if op == "+":
            print("Result:", add(a, b))
        elif op == "-":
           print("Result:", subtract(a, b))
        elif op == "*":
            print("Result:", multiply(a, b))
        elif op == "/":
            print("Result:", divide(a, b))
        else:
            print("Invalid operator")
    elif choice == "2":
        print("1. Km to Miles")
        print("2. Celsius to Fahrenheit")
        option = input("Choose (1-2): ")
        
        if option == "1":
            km = get_number("Enter km: ")
            print("Miles:", km_to_miles(km))
        elif option == "2":
            c = get_number("Enter Celsius: ")
            print("Fahrenheit:", celsius_to_fahrenheit(c))
        else:
            print("Invalid option")
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Invalid choice, try again.")
