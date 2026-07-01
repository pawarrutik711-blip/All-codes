# write a program that accept a number and check whether it is prime or not

def main():
    no = int(input("Enter any number:"))
    if no % 2 == 0:
        print("It is not a prime number")
    else:
        print("It is a prime number")

if __name__ == "__main__":
    main()