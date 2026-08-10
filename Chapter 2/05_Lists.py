# Lists are containers that store data of any type
example_list = ["Computer", "Grapes", 23, 99.802, True]
print(example_list)

example_list[4] = False
print(example_list) # Lists can be changed- unlike strings. Also, lists can be indexed like strings

example_list.append("New?") # Appends an element at the end
print(example_list)

print()
num = [1,3,4,7,6,9,22,0,-43]
print(num)
num.sort() # Sort in ascending order
print(num)
num.reverse() # Reverse the string
print(num)
num.insert(3, 99) # Inserts 99 at pos 3
print(num)
num.pop(2) # Deletes the second element. if not specified: Removes the last
print(num)
num.remove(99) # Printing here gives None
print(num)

# Tupple is formed by () and can NOT be changed. it's the immutable version of Lists
tupp = (1,)
print(type(tupp))
tupp2 = (1)
print(type(tupp2)) # This returns an  integer instead
print(tupp.index(1))
print(tupp.count(1))

# Unpacking tuples:
tupp3 = (1,2,3,4,5,6)
a,b,c,d,e,f = tupp3
print(a,b,c,d,e,f)

# Lists inside lists is also allowed in python btw
