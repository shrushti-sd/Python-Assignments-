def Palindrome(No):
    value = str(No)
    return value == value [::-1]


def main():
    No = int(input("Enter a number :"))
    Ans = Palindrome(No)
    if Palindrome(No):
        print("Palindrome")
    else:
        print("Not  Palindrome")


if __name__=="__main__":
    main()