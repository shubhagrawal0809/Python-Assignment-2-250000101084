# Q26: Check whether a person is eligible to vote
def read_int(prompt):
    while True:
        try:
            age = int(input(prompt))
            if age < 0:
                print("Please enter a valid age.")
                continue
            return age
        except ValueError:
            print("Invalid input. Please enter an integer.")


def main():
    age = read_int("Enter age: ")
    if age >= 18:
        print("The person is eligible to vote.")
    else:
        print("The person is not eligible to vote.")


if __name__ == "__main__":
    main()
