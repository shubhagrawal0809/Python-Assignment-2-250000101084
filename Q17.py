# Q17: Check even or odd using a bitwise operator
def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter an integer.")


def main():
    number = read_int("Enter an integer: ")
    if number & 1:
        print(number, "is odd.")
    else:
        print(number, "is even.")


if __name__ == "__main__":
    main()
