age=int(input("Enter Your Age"))
membership=bool(int(input("is customer a member? [1/0]")))
if age<12:
    price=0
elif age>12 and age<60:
    
    if membership== "1":
        price=150

    else:
        price=200
elif age<60:
    price =100
print(f"Your ticket price is {price}")
    
