# Simple Calculator
# Performs basic arithmetic operations: addition, subtraction, multiplication, division

def add(a, b):
    """Return the sum of two numbers."""
    return a + b

def subtract(a, b):
    """Return the difference of two numbers."""
    return a - b

def multiply(a, b):
    """Return the product of two numbers."""
    return a * b

def divide(a, b):
    """Return the quotient of two numbers. Handles division by zero."""
    if b == 0:
        return "Error: Division by zero is not allowed."
    return a / b

def run_calculator():
    """Main calculator loop with menu."""
    print("=" * 30)
    print("      Simple Calculator")
    print("=" * 30)

    while True:
        # Display menu
        print("\n1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Exit")

        choice = input("\nChoose operation: ").strip()

        if choice == "5":
            print("Goodbye!")
            break

        if choice not in ["1", "2", "3", "4"]:
            print("Invalid choice. Please select 1 to 5.")
            continue

        # Get numbers from user
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input. Please enter numeric values.")
            continue

        # Perform selected operation
        if choice == "1":
            result = add(num1, num2)
            print(f"Result = {result}")
        elif choice == "2":
            result = subtract(num1, num2)
            print(f"Result = {result}")
        elif choice == "3":
            result = multiply(num1, num2)
            print(f"Result = {result}")
        elif choice == "4":
            result = divide(num1, num2)
            print(f"Result = {result}")

# Run the calculator
run_calculator()
