# Operators in Python
# 1. Arthimetic: +, -, *, /, etc.
# 2. Assignment: =, +=, -=, etc. (= to assign, == to compare)
# 3. Comparrison: ==, >, <, >=, !=, etc. (!= means not equal to btw)
# 4. Logical: and, or, not

# Example Script

import random
print("--- Running the script... ---") # This is basically decoration

a = random.randint(1,1000) # Set up values of a
b = random.randint(2000,1001000) # Set up another values of b
b = b*0.001
print("Current a:", a)
print("Current b:", b)
print("Is a less than b? Ans:",a<b)

# Print gives us value(s) like 'class <int>'
print("Type of a:", type(a))
print("Type of b:", type(b))

# Using an if/else to add or subtract values from b
flip = random.choice(["Heads","Tails"])
if flip == "Heads":
    b += random.randint(1,1000)
else:
    b -= random.randint(1,1000)

# Changing the Value of b above

print()
print("... Setting up a new b")
print("New b =", b)
print("Is a less than b now? Ans:",a<b)
print("Type of new b:", type(b))
print()

# Another thing here.. This has a whole truth table that you can see later
print("True or False is", True or False)
print("True and False is", True and False)

# To convert across variables: eg. float(a), str(a), or int(a)
c = random.randint(1,50)
print()
print("--- Now changing variables types ---")
print("Test Variable: c =", c)
c = float(c)
print("Changed to float!, New variable type:", type(c))
print(c)
c = int(c)
print("Changed to integer!, New variable type:", type(c))
print(c)
c = str(c)
print("Changed to string!, New variable type:", type(c))
print(c)