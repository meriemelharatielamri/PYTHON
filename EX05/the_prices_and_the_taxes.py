#EX:05
product=str(input("the name of the product:"))
price=float(input("the price of one product"))
number=int(input("the number of the sold product:"))
totale=price*number
taxe=totale*20/100
totale_with_taxes=totale+taxe
print("the name of the product is:",product)
print("the price of one product is",price)
print("the number of the sold product is:",number)
print("the totale is:",totale)
print("the taxe is:",taxe)
print("the totale with the taxe:",totale_with_taxes)
#the end