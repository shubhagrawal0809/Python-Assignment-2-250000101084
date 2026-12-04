# Q46: Print 1 to 20 skipping multiples of 3 using continue
def main():
    for number in range(1, 21):
        if number % 3 == 0:
            continue
        print(number, end=" ")
    print()


if __name__ == "__main__":
    main()
