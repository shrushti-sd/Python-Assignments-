def Display(n):
    sum = 0
    for i in range(1,n):
        if n % i == 0:
            sum += i
    return sum == n

def main():
    n = int(input("Enter a number :"))

    if Display(n):
        print("Perfect Number")
    else:
        print("Not Perfect Number")

if __name__ == "__main__":
    main()