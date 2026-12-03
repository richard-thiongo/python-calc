def getNumber(prompt):
    """Ask for  number until the user enters a valid number"""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input.")

def format_result(value):
    """"Show whole numbers"""
    if isinstance(value, float) and value.is_integer():
        return int(value)
    return value

def calculator():
    print("==================")
    print("PYTHON CALCULATOR")
    print("==================")


    operations = {
        "1":("+", lambda a,b : a+b),
        "2":("-", lambda a,b : a-b),
        "3":("*", lambda a,b : a*b),
        "4":("/", lambda a,b : a/b),
        "5":("%", lambda a,b : a%b),
        "6":("**", lambda a,b : a**b),
    }


    while True:
        print("\nSelect operation:")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Modulus (%)")
        print("6. Power(**)")
        print("7. Exit")

        choice = input("\nEnter your choice (1-7): ").strip()

        if choice == "7":
            print("Goodbye")
            break

        if choice not in operations:
            print("Invalid choice.")
            continue

        num1 = getNumber("Enter first number:")
        num2 = getNumber("Enter second number:")

        symbol, operations = operations[choice]

        if choice in ("4", "5") and num2 == 0:
            print("Error: cannot divide by zero")
            continue
        try:
            result = operations(num1, num2)
        except OverflowError:
            print("Error: Result too larger to calculate")
            continue
        print(f"\nResult: {format_result(num1)} {symbol} {format_result(num2)}={format_result(result)}")


calculator()
