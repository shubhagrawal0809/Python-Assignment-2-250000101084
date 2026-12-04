# Q05: Square and cube using arithmetic operators
def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")


def main():
    number = read_number("Enter a number: ")
    square = number * number
    cube = number * number * number
    print("Square =", square)
    print("Cube =", cube)


if __name__ == "__main__":
    main()
