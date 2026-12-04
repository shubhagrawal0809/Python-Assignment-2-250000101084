# Q19: Demonstrate identity operators is and is not
def main():
    a = [1, 2, 3]
    b = a
    c = [1, 2, 3]
    print("a is b:", a is b)
    print("a is c:", a is c)
    print("a is not c:", a is not c)


if __name__ == "__main__":
    main()
