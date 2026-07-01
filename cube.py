# write a program that accepts one number and print cube of that number

def main():
    no = int(input("Enter any number:"))

    ret = no * no * no

    print("the cube is:", ret)


if __name__ == "__main__":
    main()