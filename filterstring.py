# write a lambda function using filter () which accepts a list of strings and returns a list of strings which have length greater than 5

greaterthan5 = lambda data : len(data) > 5

def main():
    data = []
    n = int(input("enter the number of strings:"))
    for i in range(n):
        data.append(input(f"enter the {i+1} string:"))

    print("the list of string is:", data)

    ret = list(filter(greaterthan5, data))

    print("The strings are:", ret)

if __name__ == "__main__":
    main()