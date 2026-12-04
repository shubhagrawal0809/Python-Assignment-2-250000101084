# Q01: Addition, subtraction, multiplication and division
def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")


def main():
    a = read_number("Enter first number: ")
    b = read_number("Enter second number: ")
    print("Addition =", a + b)
    print("Subtraction =", a - b)
    print("Multiplication =", a * b)
    if b == 0:
        print("Division = undefined (cannot divide by zero)")
    else:
        print("Division =", a / b)


if __name__ == "__main__":
    main()
