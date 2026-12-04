# Q30: Calculate electricity charges using slabs with nested if
def read_number(prompt):
    while True:
        try:
            units = float(input(prompt))
            if units < 0:
                print("Please enter non-negative units.")
                continue
            return units
        except ValueError:
            print("Invalid input. Please enter a number.")


def main():
    units = read_number("Enter units consumed: ")
    if units <= 100:
        bill = units * 1.5
    else:
        if units <= 200:
            bill = 100 * 1.5 + (units - 100) * 2.5
        else:
            if units <= 300:
                bill = 100 * 1.5 + 100 * 2.5 + (units - 200) * 4.0
            else:
                bill = 100 * 1.5 + 100 * 2.5 + 100 * 4.0 + (units - 300) * 6.0
    print("Electricity bill =", bill)


if __name__ == "__main__":
    main()
