# write a program to find the number is palindrome or not
def main():
    no = int(input("Enter any number:"))
    temp = no
    reverse = 0
    while no > 0:
        digit = no % 10
        reverse = reverse * 10 + digit
        no //= 10
    if temp == reverse:
        print(f"{temp} is a palindrome number")
    else:
        print(f"{temp} is not a palindrome number")

if __name__ == "__main__":
    main()