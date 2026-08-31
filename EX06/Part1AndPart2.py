#EX:06/part:01:shopping list
products=["oranges","pads","apples","pencils","books"]
print(products)
print(products[1])
products.remove("oranges")
products.append("juices")
products[1]="chocolates"
print(products)
#the end


#EX:06/part:02:Numbers List
numbers=[19,15,67,-88,1,33]
print(max(numbers))
print(min(numbers))
print(sorted(numbers))   #from the min to the max
print(sorted(numbers, reverse=True))   #from the max to the min
print(list(reversed(numbers)))  #reversing the order of the list
numbers.append(12)   #add
numbers.remove(-88)  #remove
numbers[2]=8   #replacing
print(len(numbers))   #the lenght
print(numbers)
#the end






