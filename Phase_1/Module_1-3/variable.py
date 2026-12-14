item = [1,2]  # item is pointing to object [1,2] but because of mutation it will print 1,2,3.
alias = item  # now alias is pointing to the same object = 1,2 and adding 3 because of mutation.
# alias.append(3,4)  we can only append 1 value.
alias.append(3)
print (item)
print (alias)
item = [6]
print("after rebinding items:", item)
print("alias stays:", alias)