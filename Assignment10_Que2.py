def NaturalNumbers(n):
    sum = n * (n+1) // 2
    print("The sum of n number is : ",sum)

def main():
    n = int(input("Enter a number :"))

    Ans = NaturalNumbers(n)

if __name__ == "__main__":
    main()