num = int(input("Enter a number: "))

if num % 3 == 0:
    if num % 5 == 0:
        print("Fizz Buzz")
    else:
        print("Fizz")
else:
    if num % 5 == 0:
        print("Buzz")
    else:
        print(num)