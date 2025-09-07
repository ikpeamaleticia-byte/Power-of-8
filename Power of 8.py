def is_power_of_eight(num):
    if num <= 0:
        return False  
    while num % 8 == 0:
        num = num // 8
    return num == 1
num = input("Enter a number: ")
try:
    number = int(num)

    if is_power_of_eight(number):
        print(f"{number} is a power of 8!")
    else:
        print(f"{number} is NOT a power of 8.")

except ValueError:
    print("That's not a number!")
