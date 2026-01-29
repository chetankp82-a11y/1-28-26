amount=int(input("Please enter amount for withdraw:"))
note1=amount//100
note2=(amount%100)//50
note3=((amount%100)%50)//10
print("The number of 100 dollers notes is:",note1)
print("The number of 50 dollers notes is:",note2)
print("The number of 10 dollers notes is:",note3)