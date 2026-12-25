def Display(No1,No2):
    Add = No1 + No2
    print(Add)
    Substract = No1 - No2
    print(Substract)
    Multiply = No1 * No2
    print(Multiply)
    Division = No1 // No2
    print(Division)


def main():
    No1 = int(input("Enter first number :"))
    No2 = int(input("Enter second number :"))

    Ans = Display(No1,No2)



if __name__ == "__main__":
    main()