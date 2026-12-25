def BinaryNumber(Number):
    binary = ""
    if Number == 0:
        binary = "0"
    while Number > 0:
        remainder = Number % 2
        binary = str(remainder) + binary
        Number = Number // 2

    return binary

def main():
    Number = int(input("Enter the Number :"))
    
    Ans = BinaryNumber(Number)

    print(Ans)
    
if __name__ == "__main__":
    main()