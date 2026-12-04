# Q02: Floor division and modulus operators
def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter an integer.")


def main():
    a = read_int("Enter first integer: ")
    b = read_int("Enter second integer: ")
    if b == 0:
        print("Cannot divide by zero.")
        return
    print("Floor division (a // b) =", a // b)
    print("Modulus (a % b) =", a % b)


if __name__ == "__main__":
    main()
