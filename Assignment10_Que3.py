def Factorial(n):
    a = 1
    for i in range (1,n+1):
        a = a*i

    print("The Factorial of ",n ,"is",a)

def main():
    n = int(input("Enter a number :"))

    Ans = Factorial(n)

if __name__ == "__main__":
    main()