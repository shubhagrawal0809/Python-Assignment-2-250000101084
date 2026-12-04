# Q29: Check whether a number is divisible by 5 and 11
def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter an integer.")


def main():
    number = read_int("Enter a number: ")
    if number % 5 == 0 and number % 11 == 0:
        print(number, "is divisible by both 5 and 11.")
    else:
        print(number, "is not divisible by both 5 and 11.")


if __name__ == "__main__":
    main()
