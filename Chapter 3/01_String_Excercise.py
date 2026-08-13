import re

word = 'Shenanigan'
print(word[0],word[1]) # Get 'S h' in output
print(word[4], word[3]) # Get 'a n' in output
print(word[2:10]) # Get 'enanigan' in output
print(word[0:9:4]) # Get 'Saa' as output

test = '\nvisit the stores xyz.store.in and abc.store.com for getting more RAM. For more info, visit the store...store 1'
print(re.sub('(?<=\.)store(?=\.)', 'exclusives', test)) # Replace the url to <name>.shop.in
# Remember escape character is '\' NOT '/'. BACKSLASH, NOT the other one!!!

string = 'He said, "Let Us Python"'
string2 = "He said, \"Let Us Python\""
print(f"\nAre both strings stored the same? It's {string==string2}! The string was '{string}' btw...")
# Both the above examples string the same string in two different ways

print(re.search('<.+>','<ababa><ab><k>')) # Greedy. Quantifier swallows all the similar patterns!
print(re.search('<.+?>','<ababa><ab><k>')) # Lazy. Qualtifier does the minimum work!

statement = "The Terrible Tiger Tore The Towel"
print(statement[0] + re.sub("T", "t", statement[1:]))
print(re.sub(r'(?<!^)T', 't', statement)) # Two ways to say the same thing. One way is removing the character from regex (M1), and other is using lookaround...



