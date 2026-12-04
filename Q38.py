# Q38: Sum of digits of a number
def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter an integer.")


def main():
    number = abs(read_int("Enter a number: "))
    total = 0
    while number > 0:
        total += number % 10
        number //= 10
    print("Sum of digits =", total)


if __name__ == "__main__":
    main()
