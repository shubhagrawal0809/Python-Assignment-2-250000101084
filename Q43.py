# Q43: Multiplication table from 1 to 10 using nested loops
def main():
    for i in range(1, 11):
        for j in range(1, 11):
            print("{} x {} = {}".format(i, j, i * j))
        print()


if __name__ == "__main__":
    main()
