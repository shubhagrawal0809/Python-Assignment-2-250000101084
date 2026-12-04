# Q27: Assign grades based on marks using if-elif-else
def read_number(prompt):
    while True:
        try:
            marks = float(input(prompt))
            if marks < 0 or marks > 100:
                print("Please enter marks between 0 and 100.")
                continue
            return marks
        except ValueError:
            print("Invalid input. Please enter a number.")


def main():
    marks = read_number("Enter marks: ")
    if marks >= 90:
        grade = "A"
    elif marks >= 80:
        grade = "B"
    elif marks >= 70:
        grade = "C"
    elif marks >= 60:
        grade = "D"
    else:
        grade = "F"
    print("Grade =", grade)


if __name__ == "__main__":
    main()
