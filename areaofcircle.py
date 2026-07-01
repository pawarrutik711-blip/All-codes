# write a program which accepts the radius of circle and print its area

Areaofcircle = lambda no : 3.14 * no * no

def main():
    no = int(input("Enter radius of circle:"))

    ret = Areaofcircle(no)

    print("Area of circle is:",ret)


if __name__ == "__main__":
    main()