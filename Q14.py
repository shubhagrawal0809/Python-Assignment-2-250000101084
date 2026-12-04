# Q14: Check whether a number is divisible by both 3 and 5
def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter an integer.")


def main():
    number = read_int("Enter a number: ")
    if number % 3 == 0 and number % 5 == 0:
        print(number, "is divisible by both 3 and 5.")
    else:
        print(number, "is not divisible by both 3 and 5.")


if __name__ == "__main__":
    main()
