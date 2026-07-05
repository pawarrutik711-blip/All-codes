# write a lambda function using reduce () which accepts a list of numbers and returns the minimum element


from functools import reduce

minimum = lambda no1 , no2 : no1 if no1 < no2 else no2

def main():
    data = []
    n = int(input("Enter the number of elements int the list:"))
    for i in range(n):
        data.append(int(input(f"enetr the {i+1} element in the list:")))
    print("the list of elements is:", data)
    ret = reduce(minimum, data)
    print("the minimum element in the list is:", ret)

if __name__ == "__main__":
    main()
