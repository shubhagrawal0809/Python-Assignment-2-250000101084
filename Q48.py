# Q48: Demonstrate the else clause of a for loop
def main():
    target = 5
    numbers = [1, 2, 3, 4, 5, 6]
    for number in numbers:
        if number == target:
            print("Found", target, "in the list.")
            break
    else:
        print(target, "was not found.")
    for number in numbers:
        if number == 99:
            print("Found 99 in the list.")
            break
    else:
        print("99 was not found (for-else executed).")


if __name__ == "__main__":
    main()
