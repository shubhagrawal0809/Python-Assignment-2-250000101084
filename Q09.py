# Q09: Last digit of an integer using arithmetic operators
def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter an integer.")


def main():
    number = read_int("Enter an integer: ")
    last_digit = abs(number) % 10
    print("Last digit =", last_digit)


if __name__ == "__main__":
    main()
