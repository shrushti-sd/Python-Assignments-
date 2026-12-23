def Multiplication(No):
    for i in range (1,11):
        print(No*i)
    
def main():
    No = int(input("Enter a Number :"))

    Ans = Multiplication(No)


if __name__ == "__main__":
    main()