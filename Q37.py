# Q37: Count the number of digits in an integer
def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter an integer.")


def main():
    number = abs(read_int("Enter an integer: "))
    if number == 0:
        print("Number of digits = 1")
        return
    count = 0
    while number > 0:
        count += 1
        number //= 10
    print("Number of digits =", count)


if __name__ == "__main__":
    main()
