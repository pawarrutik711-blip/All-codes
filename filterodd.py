# write a lambda function using filter () which accepts a list of numbers and returns a list of odd numbers from the list
odd = lambda no : no % 2 == 1
def main():
    data = []
    n = int(input("enter the number of elements in list:"))
    for i in range(n):
        data.append(int(input(f"data {i+1} in the list:")))
    ret = list(filter(odd, data))
    print("the odd numbers in the list are:", ret)




if __name__ == "__main__":
    main()