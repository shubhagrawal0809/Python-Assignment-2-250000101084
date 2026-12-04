# Q04: Demonstrate all compound assignment operators
def main():
    value = 20
    print("Initial value:", value)
    value += 5
    print("After += 5:", value)
    value -= 3
    print("After -= 3:", value)
    value *= 2
    print("After *= 2:", value)
    value /= 4
    print("After /= 4:", value)
    value //= 2
    print("After //= 2:", value)
    value %= 3
    print("After %= 3:", value)
    value **= 3
    print("After **= 3:", value)


if __name__ == "__main__":
    main()
