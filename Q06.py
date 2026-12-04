# Q06: Difference between / and // operators
def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")


def main():
    a = read_number("Enter first number: ")
    b = read_number("Enter second number: ")
    if b == 0:
        print("Cannot divide by zero.")
        return
    print("True division (a / b) =", a / b)
    print("Floor division (a // b) =", a // b)


if __name__ == "__main__":
    main()
