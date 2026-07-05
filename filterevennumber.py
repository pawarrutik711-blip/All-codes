# write a lambda function using filter () which accept list of number and return the count of even number


even = lambda no : no % 2 ==0

def main():
    data = []
    n = int(input("enter list of number you eneterd:"))
    for i in range(n):
        data.append(int(input(f"enter {i+1} number:")))

    print("The list of number is:", data)

    ret = list(filter(even, data))
    print("The even numbers are:", ret)

    print ("The count of even number is:", len(ret))

if __name__ == "__main__":
    main()
