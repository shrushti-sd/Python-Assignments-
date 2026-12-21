from sys import getsizeof

Value = int(input("Enter a number: "))
print(type(Value))
print(id(Value))
print(getsizeof(Value))