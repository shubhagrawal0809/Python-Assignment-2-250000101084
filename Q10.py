# Q10: Sum of digits of a two-digit number
def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter an integer.")


def main():
    number = read_int("Enter a two-digit number: ")
    number = abs(number)
    if number < 10 or number > 99:
        print("Please enter a valid two-digit number.")
        return
    tens = number // 10
    ones = number % 10
    print("Sum of digits =", tens + ones)


if __name__ == "__main__":
    main()
