# write a program which accepts two nubers and prints addition, subtraction, multiplication and division

def multiplication(no1, no2):
    result = no1 * no2
    return result
def Addition(no1, no2):
    result = no1 + no2
    return result
def Substraction(no1, no2):
    result = no1 - no2
    return result
def Division(no1, no2):
    result = no1 / no2
    return result
    

def main():
    no1 = int(input("Enter any number:"))
    no2 = int(input("Enter any number:"))

    ret = multiplication(no1, no2)

    print("multiplication is:", ret)

    ret = Addition(no1, no2)

    print("Addition is:", ret)

    ret = Substraction(no1, no2)

    print("Substraction is:", ret)

    ret = Division(no1, no2)

    print("Division is:", ret)


if __name__ == "__main__":
    main()