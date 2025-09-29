# Simple Calculator in Python
# A beginner-friendly project

def calculator():
    print("Welcome to the Simple Calculator 🧮")
    print("You can perform operations: addition (+), subtraction (-), multiplication (*), division (/)")
    print("Type 'exit' to quit the program")

    while True:
        # Get operation from user
        operation = input("\nChoose operation (+, -, *, /): ")

        if operation.lower() == "exit":
            print("Calculator closed. 👋")
            break

        if operation not in ["+", "-", "*", "/"]:
            print("⚠️ Invalid operation, try again.")
            continue

        try:
            num1 = float(input("Enter the first number: "))
            num2 = float(input("Enter the second number: "))

            if operation == "+":
                result = num1 + num2
            elif operation == "-":
                result = num1 - num2
            elif operation == "*":
                result = num1 * num2
            elif operation == "/":
                if num2 == 0:
                    print("⚠️ Cannot divide by zero!")
                    continue
                result = num1 / num2

            print(f"Result: {result}")

        except ValueError:
            print("⚠️ Please enter valid numbers.")


# Run the program
if __name__ == "__main__":
    calculator()
