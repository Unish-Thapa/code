membership=input("is user a member? (true or false)")
purchase=input("enter the total amount of purchase")
if purchase > 1000 and membership =='true':
    discount= purchase*20/100
    print(f"discount amount after 20% discount={discount}")
elif purchase>1000 and membership == "false":
  discount=purchase - purchase*10/100
  print(f"discount amount after 10% discount {discount}")
else:
   print("no discount")
   

