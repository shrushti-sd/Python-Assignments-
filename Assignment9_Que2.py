def CheckGreater(num1, num2):
    if num1 > num2:
        return num1
    else:
        return num2

    
def main():
    num1= int(input("Enter first number :"))
    num2= int(input("Enter second number :"))

    Result = CheckGreater(num1,num2)

    print(Result," is greater ")
    

if __name__ == "__main__":
    main()

    