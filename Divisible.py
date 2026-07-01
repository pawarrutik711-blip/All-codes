# write a program which accepts one number and checks wether it is divisible by 3 and 5

def main():
    no = int(input("Enter your number:"))
    if no % 3 == 0 and no % 5  == 0:
        print("divided by 3 & 5")
    else:
        print("not divided by 3 & 5")

if __name__ == "__main__":
    main()