# First let's get a string example
name = "Innsaute"

# Counting in python starts from 0, and reverse starts from -1
print(f"This gives 0th, 1st and 2nd chars: '{name[0:3]}'")

# To count: the format is [starts_with:End_with(Not Included):Skip_steps].
# not writting anything assumes 0 for first, and last for the next option
# For example:
print(f"This skips every second char: {name[0::2]}")

# Other string functions:
print(f"Returns length of \"Test\" : {len("Test")}") # Backslash to allow double quotes
print(f'Gives True of False ("String_Test".endswith("est")): {"String_Test".endswith("est")}') # Gives True/False
print(f"Gives count of s in \"asdfghjkl\": {"asdfghjkl".count("s")}")
# .capitalise capitalises the first character of string
# Strings are immutable

# Run this to see all the string functions
print("Here are all the string functions:\n", dir(""))

# Also strings are immutable. You can not do a change like below:
# string = "Harry"
# string[3] = "u"
# ^^ This will give a type error...
