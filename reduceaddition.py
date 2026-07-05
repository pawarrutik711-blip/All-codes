# write a lambda function using reduce () which accepts a list of numbers and returns addition of all elements


from functools import reduce

addition = lambda no1, no2 : no1 + no2

def main():
    data = []
    n = int(input("Enter the number of elements in the list:"))
    for i in range(n):
        data.append(int(input(f"enter the {i+1} element in the list:")))

    print("the list of elements is:", data)
    ret = reduce(addition, data)
    print("the addition of all elements in the list is:", ret)

if __name__ == "__main__":
    main()