# write a lambda function using filter () which accepts a list of numbers and return list of numbers divisible by 3 & 5

divisible = lambda no : no % 3 == 0 and no % 5 == 0

def main():
    data = []
    n = int(input("enter the number of elements:"))
    for i in range(n):
        data.append(int(input(f"enter the {i+1} element:")))

    print("the list of element is:", data)

    ret = list(filter(divisible, data))

    print("The numbers divisible by 3 & 5 are:", ret)

if __name__ == "__main__":
    main()