# write a lambda function which accepts one number and print true if the number is even otherwise print false
even = lambda no : print("True") if no % 2 == 0 else print("false")

def main():
    no1 = int(input("Enter a number:"))

    ret = even(no1)
    print(ret)


if __name__ == "__main__":
    main()