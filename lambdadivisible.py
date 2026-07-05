# write a program which accepts a number and check whether the number is divisible by 5 or not using lambda function
divisible = lambda no : no % 5 == 0

def main():
    no = int(input("Enter a number:"))
    ret = divisible(no)
    if ret == True:
        print("It is divisible by 5")
    else:
        print("It is not divisible by 5")




if __name__ == "__main__":
    main()