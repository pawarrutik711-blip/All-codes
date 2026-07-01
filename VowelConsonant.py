# write a program which accepts one character and check whether it is vowel or consonant

def main():
    ch = input("Enter any alphabate from A To Z: ")
    if ch in ("A", "E", "I", "O", "U", "a", "e", "i", "o", "u"):
        print("it is vowel")
    else:
        print("It is consonant")


if __name__ == "__main__":
    main()