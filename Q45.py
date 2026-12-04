# Q45: Demonstrate the break statement in a loop
def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter an integer.")


def main():
    limit = read_int("Enter a stop limit: ")
    for number in range(1, 101):
        if number > limit:
            print("Breaking at", number)
            break
        print(number, end=" ")
    print()


if __name__ == "__main__":
    main()
