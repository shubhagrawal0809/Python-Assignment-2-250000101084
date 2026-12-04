# Q47: Demonstrate the pass statement inside a loop
def main():
    for number in range(1, 6):
        if number == 3:
            pass
        else:
            print("Number:", number)


if __name__ == "__main__":
    main()
