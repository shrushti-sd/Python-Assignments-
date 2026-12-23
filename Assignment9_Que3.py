def Square(Value):
    Result =  Value * Value 
    return Result

def main():
    Value = int(input("Enter a number :"))

    Ans = Square(Value)

    print(Ans)

if __name__ == "__main__":
    main()