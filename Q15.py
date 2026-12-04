# Q15: Demonstrate bitwise AND, OR and XOR
def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter an integer.")


def main():
    a = read_int("Enter first integer: ")
    b = read_int("Enter second integer: ")
    print("a & b =", a & b)
    print("a | b =", a | b)
    print("a ^ b =", a ^ b)


if __name__ == "__main__":
    main()
