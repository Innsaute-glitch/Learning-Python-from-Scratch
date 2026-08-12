import keyword
print("List of keywords:", keyword.kwlist)

number = 17
print(f"\nBinary equivalent of {number} is", bin(number))

number2 = 19.4432
print(f"Absolute Values of {number2} and {number2*(-1)} both are {abs(number2)}!")

print(f"DivMod of of {number} and {number2} is {divmod(number, number2)}. This data is: {type(divmod(number, number2))}") # Gives quotient and remainder - Two answers in a tuple

import re
print()
# s = "Bombaywala"
# print(re.search("bay", s))
# print(re.search('[0-9][0-9][0-9][0-9][0-9][0-9]', 'sffvasf440010fv'))
# print(re.search('[^0-9]', '9200WJsffvasf440010fv'))
# # Here, is we set the [] as '[ba]' for example, it looks for b or a. Use '[b][a]' for searching for 'ba'
# print(re.search('[bc]at', 'batman'))
# print(re.search('[bc]at', 'catman'))
# print(re.search('[bc]at', 'ratman'))
# print(re.search('[a-z|0-9]', 'Bat'))
print(re.search('<.+>', '<abababab><2828>'))
