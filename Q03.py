# Q03: Remainder without using the modulus operator
def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter an integer.")


def main():
    a = read_int("Enter dividend: ")
    b = read_int("Enter divisor: ")
    if b == 0:
        print("Cannot divide by zero.")
        return
    quotient = a // b
    remainder = a - (b * quotient)
    print("Remainder =", remainder)


if __name__ == "__main__":
    main()
