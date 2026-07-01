# write a program to find the sum of digits in a number

def main():
    no = int(input("Enter any number:"))
    total = 0
    for digit in str(no):
        total += int(digit)
    print("Sum of digits is:", total)

if __name__ == "__main__":
    main()