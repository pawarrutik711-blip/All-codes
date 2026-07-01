# write a program to find the factorial of a number
def main():
    no = int(input("Enter any number:"))

    for i in range(1, no + 1):
        fact = 1
        for j in range(1, i + 1):
            fact *= j
        print(f"Factorial of {i} is: {fact}")


if __name__ == "__main__":
    main()