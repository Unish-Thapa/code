usage=int(input("enter electricity usage in unit"))
if usage<100:
    cost= usage*5
elif usage<=300:
    cost=100*5
    cost +=(usage-100)*8
else:
    cost=100*5
    cost +=200*8
    cost +=(usage-300)*10
print("YOUR CHARGE OF ELECTRICITY",cost)

