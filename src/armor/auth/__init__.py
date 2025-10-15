def some_function(number: int) -> None:
    print(f"address of number: {hex(id(number))}")
    number = 667
    print(f"address of number after comparison: {hex(id(number))}")


num = 667
print(f"address of num: {hex(id(num))}")
some_function(num)

print(num.__class__)
print(int.__base__)
print(int.__bases__)
print(int.__mro__)