# Q23: Find the greatest among two numbers
def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")


def main():
    a = read_number("Enter first number: ")
    b = read_number("Enter second number: ")
    if a > b:
        print("Greatest =", a)
    elif b > a:
        print("Greatest =", b)
    else:
        print("Both are equal.")


if __name__ == "__main__":
    main()
