# Q25: Check whether a year is a leap year
def read_int(prompt):
    while True:
        try:
            year = int(input(prompt))
            if year <= 0:
                print("Please enter a positive year.")
                continue
            return year
        except ValueError:
            print("Invalid input. Please enter an integer.")


def main():
    year = read_int("Enter a year: ")
    if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
        print(year, "is a leap year.")
    else:
        print(year, "is not a leap year.")


if __name__ == "__main__":
    main()
