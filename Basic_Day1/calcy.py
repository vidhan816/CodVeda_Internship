print("Welcome to Simple Calculator Program")

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def division(a, b):
    if b == 0:
        return "Error: Division by zero is not allowed"
    return a / b


while True:
    choice = input(
        "\nChoose from the following functions:"
        "\n1. Add"
        "\n2. Subtract"
        "\n3. Multiply"
        "\n4. Division"
        "\n5. Exit"
        "\nEnter your choice: "
    )

    if choice in ['1', '2', '3', '4']:
        n = float(input("Enter first number: "))
        m = float(input("Enter second number: "))

        if choice == '1':
            print("Result:", add(n, m))
        elif choice == '2':
            print("Result:", subtract(n, m))
        elif choice == '3':
            print("Result:", multiply(n, m))
        elif choice == '4':
            print("Result:", division(n, m))

    elif choice == '5':
        print("Exiting the program...")
        break

    else:
        print("Invalid Choice!")
