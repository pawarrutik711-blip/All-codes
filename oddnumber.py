# write a program which accept one number and print all odd number till that number
def main():
    no = int(input("Enter any number:"))

    for i in range(1, no + 1):
        if i % 2 == 1:
            print("odd numbers are:", i)


if __name__ == "__main__":
    main()