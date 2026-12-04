# Q16: Demonstrate left-shift and right-shift operators
def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter an integer.")


def main():
    number = read_int("Enter an integer: ")
    shift = read_int("Enter shift count: ")
    print("Left shift (number << shift) =", number << shift)
    print("Right shift (number >> shift) =", number >> shift)


if __name__ == "__main__":
    main()
