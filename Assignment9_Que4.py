def Cube(Value):
    Result = Value*Value*Value
    return Result

def main():
    Value = int(input("Enter a number :"))

    Ans = Cube(Value)

    print(Ans)

if __name__ == "__main__":
    main()