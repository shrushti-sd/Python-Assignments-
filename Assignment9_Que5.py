def Check(No):
    Result = No % 3 or 5
    return Result

def main():
    No = int(input("Enter a number :"))

    Ans = Check(No)

    print("Divisible by 3 and 5")

if __name__ == "__main__":
    main()