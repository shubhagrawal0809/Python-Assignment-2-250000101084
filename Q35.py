# Q35: Print the multiplication table of a given number
def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter an integer.")


def main():
    number = read_int("Enter a number: ")
    for i in range(1, 11):
        print("{} x {} = {}".format(number, i, number * i))


if __name__ == "__main__":
    main()
