actual_weight=int(input("enter you weight on earth"))
planet_no=int(input("enter the planet no."))
if planet_no==1:
    weight = normal_weight *.38
    print(f"weight on mercury={weight}")
elif planet_no==2:
    weight = normal_weight *.91
    print(f"weight on venus={weight}")
elif planet_no==3:
    weight = normal_weight *.38
    print (f"weight on mars={weight}")
elif planet_no==4:
    weight = normal_weight *2.53
    print(f"weight on jupiter={weight}")
elif planet_no==5:
    weight = normal_weight *1.07
    print(f"weight on saturn={weight}")
elif planet_no==6:
    weight = normal_weight *.89
    print(f"weight on uranus={weight} ")
elif planet_no==7:
    weight = normal_weight *1.14
    print(f"weight on neptune is={weught}")
else:
    print("planet no. invalid")
