def OddNumber(n):
    for i in range (1,n-1,2):
        print(i)

def main():
    n = int(input("Enter a number :"))

    Ans = OddNumber(n)

if __name__ == "__main__":
    main()