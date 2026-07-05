# write a lambda function using filter () which accepts a list of numbers and returns a list of even numbers from the list

even = lambda no : no % 2 == 0
def main():
    data = []
    n = int(input("Enter the number of elements in the list:"))
    for i in range(n):
        data.append(int(input(f"enter the {i+1} element in the list:")))

    print("the list of elements is:", data)

    ret = list(filter(even, data))
    print("the even numbers in the list are:", ret)


if __name__ == "__main__":
    main()