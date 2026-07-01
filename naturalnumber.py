# write a program which accept one number and print sum of first n natural numbers

def main():
    n = int(input("Enter number:"))
    sum = (n * (n + 1)) // 2

    print("Sum of first",n,"natural numbers is:",sum)



if __name__ == "__main__":
    main()