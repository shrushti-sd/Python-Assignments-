def CheckPrime(No):
    
    if No<=1:
        return False

    for i in range(2,int(No**0.5)+1):
        if No % i == 0:
            return False

    return True

def main():
    No = int(input("Enter a number :"))
    Ans = CheckPrime(No)

    if Ans:
        print("Prime number")

    else:
        print("Not prime number")

if __name__=="__main__":
    main()
