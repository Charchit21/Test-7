def is_power_of_8(number):
    if number <= 0:
        return False
    while number % 8 == 0:
        number //= 8
    return number == 1
        
number = int(input("Enter a number: "))
if is_power_of_8(number):
    print(number, "is a power of 8")
else:
    print(number, "is not a power of 8")