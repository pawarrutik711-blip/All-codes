# write a program which accepts the length and width of rectangle and print its area



area = lambda no1 , no2 : no1 * no2



def main():
    length = int(input("Enter length of rectangle:"))
    width = int(input("Enter width of rectangle:"))

    ret = area(length,width)


    print("area of rectange is:",ret)



if __name__ == "__main__":
    main()