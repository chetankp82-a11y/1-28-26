print("enter marks obtained in the subjects")

PE= int(input("Physical Education: "))
language= int(input("Language:"))
math= int(input("Mathematics:"))
computers= int(input("Computers:"))
sum= PE+language+math+computers
perc= (sum/400)*100
print("The percentage of marks obtained is:", perc)
 