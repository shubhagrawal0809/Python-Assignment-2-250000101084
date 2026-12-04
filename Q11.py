# Q11: Compare two numbers using all relational operators
def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")


def main():
    a = read_number("Enter first number: ")
    b = read_number("Enter second number: ")
    print("a < b :", a < b)
    print("a > b :", a > b)
    print("a <= b:", a <= b)
    print("a >= b:", a >= b)
    print("a == b:", a == b)
    print("a != b:", a != b)


if __name__ == "__main__":
    main()
