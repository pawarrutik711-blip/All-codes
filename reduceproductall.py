# write a lambda dunction using reduce which accept the list of elements and return the product of all element
from functools import reduce

product = lambda no1, no2 : no1 * no2


def main():
    data = []
    n = int(input("Enter the number of elements:"))
    for i in range(n):
        data.append(int(input(f"Enter {i+1} element:")))
    print("The list of element is:", data)
    ret = reduce(product, data)

    print("The sum of all alement is:", ret)

if __name__ == "__main__":
    main()