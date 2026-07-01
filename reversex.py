# write a program which accepet the number and return the reverse of that number
def main():
    no = int(input("Enter any number:"))
    reverse = 0
    while no > 0:   
        digit = no % 10
        reverse = reverse * 10 + digit
        no //= 10
    print("Reverse of the number is:", reverse)
if __name__ == "__main__":
    main()