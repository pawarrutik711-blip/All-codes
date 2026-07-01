# write a program that accept one number and print all even number till that number
def main():
    no = int(input("Enter any number:"))

    for i in range(1, no + 1):
        if i % 2 == 0:
            print("even numbers are:", i)
if __name__ == "__main__":
    main()