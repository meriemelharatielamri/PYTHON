grade=float(input("Enter your grade:"))
if grade>100 or grade<0:
    print("invalide grade")
elif grade>=90:
    print("Exellente")
elif grade<=89 and grade>=80:
    print("very good")
elif grade<=79 and grade>=70:
    print("good")
elif grade<=69 and grade>=50:
    print("pass")
else:
    print("fail")

    #we use "AND" not & or &&