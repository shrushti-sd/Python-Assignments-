def sum(No):
    total = 0
    while No > 0:
        digit = No % 10
        total += digit
        No //= 10
    return total 

def main():
    No = int(input("Enter number :"))
    Ans = sum(No)
    print(Ans)


if __name__=="__main__":
    main()