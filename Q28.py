# Q28: Check whether a character is a vowel or consonant
def main():
    char = input("Enter a character: ").strip()
    if len(char) != 1 or not char.isalpha():
        print("Please enter a single alphabet character.")
        return
    if char.lower() in "aeiou":
        print(char, "is a vowel.")
    else:
        print(char, "is a consonant.")


if __name__ == "__main__":
    main()
