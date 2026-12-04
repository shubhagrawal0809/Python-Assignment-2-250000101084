# Q13: Check whether a number lies between 10 and 100
def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")


def main():
    number = read_number("Enter a number: ")
    if 10 <= number <= 100:
        print(number, "lies between 10 and 100.")
    else:
        print(number, "does not lie between 10 and 100.")


if __name__ == "__main__":
    main()
