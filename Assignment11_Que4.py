def Reverse(No):
    value = 0
    while No >  0:
        digit = No % 10
        value = value *10 + digit
        No //= 10
    return value


def main():
    No = int(input("Enter a number :"))
    Ans = Reverse(No)

    print(Ans)

if __name__=="__main__":
    main()