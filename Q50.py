# Q50: Decreasing star pattern using nested loops
def read_int(prompt):
    while True:
        try:
            rows = int(input(prompt))
            if rows < 1:
                print("Please enter a positive number.")
                continue
            return rows
        except ValueError:
            print("Invalid input. Please enter an integer.")


def main():
    rows = read_int("Enter number of rows: ")
    for i in range(rows, 0, -1):
        print("*" * i)


if __name__ == "__main__":
    main()
