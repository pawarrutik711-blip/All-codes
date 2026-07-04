 #write a lambda function which accepts one number and returns its cube
cube = lambda no : no * no * no

def main():
    no = int(input("Enter a number"))

    ret = cube(no)

    print("cube of the number is:", ret)


if __name__ == "__main__":
    main()
