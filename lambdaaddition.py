# write a lambda fumction which accepts two numbers and return their addition
addition = lambda no1, no2 : no1 + no2

def main():
    no1 = int(input("Enter first number"))
    no2 = int(input("Enter second number"))

    ret = addition(no1, no2)

    print("Addition is:", ret)


if __name__ == "__main__":
    main()