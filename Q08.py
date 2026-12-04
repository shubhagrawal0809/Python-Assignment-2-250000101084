# Q08: Swap two numbers using arithmetic operators
def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")


def main():
    a = read_number("Enter first number: ")
    b = read_number("Enter second number: ")
    print("Before swap: a =", a, "b =", b)
    a = a + b
    b = a - b
    a = a - b
    print("After swap: a =", a, "b =", b)


if __name__ == "__main__":
    main()
