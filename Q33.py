# Q33: Sum of the first N natural numbers
def read_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value < 1:
                print("Please enter a positive integer.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter an integer.")


def main():
    n = read_int("Enter N: ")
    total = 0
    for number in range(1, n + 1):
        total += number
    print("Sum of first", n, "natural numbers =", total)


if __name__ == "__main__":
    main()
