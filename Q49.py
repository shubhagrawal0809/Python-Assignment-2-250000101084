# Q49: Demonstrate the else clause of a while loop
def main():
    count = 0
    while count < 3:
        print("Count =", count)
        count += 1
    else:
        print("While-else executed because the loop ended normally.")

    count = 0
    while count < 5:
        if count == 3:
            break
        print("Count =", count)
        count += 1
    else:
        print("This will not print because of break.")


if __name__ == "__main__":
    main()
