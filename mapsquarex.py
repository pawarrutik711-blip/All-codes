# write a lambda function using map () which accepts a list of numbers and returns a list of their square of each number


square = lambda no : no * no 


def main():
    data1 = int(input("enter the first element in the list:"))
    data2 = int(input("enter the second element in the list:"))
    data3 = int(input("enter the third element in the list:"))
    data4 = int(input("enter the fourth element in the list:"))
    data5 = int(input("enter the fifth element in the list:"))
    print("the list of elements is:", [data1, data2, data3, data4, data5])

    mdata = list(map(square, [data1, data2, data3, data4, data5]))
    print("the square of the elements in the list is:", mdata)



if __name__ == "__main__":
    main()