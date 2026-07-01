# write a program which accepts the marks and display the grade of student
# >=75-Distinction
# >=60-First Class
# >=50-Second Class
# <50-Fail

def main():
    marks = int(input("Enter marks of student:"))

    if marks >= 75:
        print("Distinction")
    elif marks >= 60:
        print("First Class")    
    elif marks >= 50:
        print("Second Class")
    else:
        print("Fail")

    


if __name__ == "__main__":
    main()
