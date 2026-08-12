# To create empty sets, We use this command (as both sets and dictionaries have curly brackets)
new_set = set()
print(type(new_set))

newer_set = {1, 2, 4, 3, 4} # Sets don't let u repeat the value. It will not log it if it's repeated
print(newer_set) # Sets aren't ordered. If order is required for you, use lists!

# Also, 1 == 1.0 in python even if they are different types of data (integer and floating point)
