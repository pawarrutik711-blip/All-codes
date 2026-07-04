# write a lambda function which accepts two numbers and return the minimum number
minimum = lambda no1, no2 : no1 if no1 < no2 else no2
def main():
    no1 = int(input("Enter first number:"))
    no2 = int(input("Enter second number:"))
    ret = minimum(no1, no2)
    print("minimum number is:", ret)

if __name__ == "__main__":
    main()