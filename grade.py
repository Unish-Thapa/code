#wap which accept marks of four subject and display total marks,percentage and grade
#hint more than 70 distinction more than 60 first more 40 pass less 40 fail

eng =int(input("enter marks gained in eng"))
com =int(input ("enter marks gained in computer"))
nep =int(input("enter marks gained in nepali"))
sci =int(input ("enter marks gained in science"))
total_marks= eng + com + nep + sci
percentage = (total_marks / 400)*100
if percentage > 70:
    print("distinction")
elif percentage > 60:
    print("first division")
elif percentage > 40:
  print("pass")
else:
  print("fail")
