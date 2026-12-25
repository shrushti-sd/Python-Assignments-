def Area(Radius):
    Result = None
    PI = 3.14
    Result =  PI * Radius * Radius
    return Result


def main():
    Radius = int(input("Enter a Radius :"))

    Area_of_Circle = Area(Radius)

    print(Area_of_Circle)

if __name__ == "__main__":
    main()