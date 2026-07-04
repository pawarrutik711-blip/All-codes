# write a program which accepts two numbers and return the maxium number
maximum = lambda no1, no2 : no1 if no1 > no2 else no2

def main(): 
    no1 = int(input("Enter first number:"))
    no2 = int(input("Enter second mumber:"))
    ret = maximum(no1, no2)
    print("maximum number is:", ret)


if __name__ == "__main__":
    main()