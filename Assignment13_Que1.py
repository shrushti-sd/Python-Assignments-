def Area(length,breadth):
    Result = None
    Result = 2 *(length + breadth)           # area of rectangle
    return Result


def main():
    length = int(input("Enter a length :"))
    breadth = int(input("Enter a breadth :"))

    Area_of_Rectangle = Area(length,breadth)

    print(Area_of_Rectangle)

if __name__ == "__main__":
    main()