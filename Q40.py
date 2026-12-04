# Q40: Print all prime numbers within a given range
def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter an integer.")


def is_prime(number):
    if number < 2:
        return False
    for divisor in range(2, int(number ** 0.5) + 1):
        if number % divisor == 0:
            return False
    return True


def main():
    start = read_int("Enter start of range: ")
    end = read_int("Enter end of range: ")
    if start > end:
        start, end = end, start
    primes = [number for number in range(start, end + 1) if is_prime(number)]
    print("Prime numbers:", primes)


if __name__ == "__main__":
    main()
