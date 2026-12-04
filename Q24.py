# Q24: Find the greatest among three numbers
def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")


def main():
    a = read_number("Enter first number: ")
    b = read_number("Enter second number: ")
    c = read_number("Enter third number: ")
    if a >= b and a >= c:
        greatest = a
    elif b >= a and b >= c:
        greatest = b
    else:
        greatest = c
    print("Greatest =", greatest)


if __name__ == "__main__":
    main()
