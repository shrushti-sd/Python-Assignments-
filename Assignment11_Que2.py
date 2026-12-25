def Count(No):
    count = 0
    while No >= 1:
        No = No // 10
        count += 1
    return count

def main():
    No = int(input("Enter a number :"))
    Ans = Count(No)

    print(Ans)

if __name__=="__main__":
    main()