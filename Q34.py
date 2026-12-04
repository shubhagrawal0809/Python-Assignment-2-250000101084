# Q34: Factorial of a number using a loop
def read_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value < 0:
                print("Factorial is not defined for negative numbers.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter an integer.")


def main():
    n = read_int("Enter a number: ")
    factorial = 1
    for number in range(1, n + 1):
        factorial *= number
    print("Factorial of", n, "=", factorial)


if __name__ == "__main__":
    main()
