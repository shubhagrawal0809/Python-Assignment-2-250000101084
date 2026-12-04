# Q44: Print all pairs of numbers from 1 to 5 using nested loops
def main():
    for i in range(1, 6):
        for j in range(1, 6):
            print("({}, {})".format(i, j), end=" ")
        print()


if __name__ == "__main__":
    main()
