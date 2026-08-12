import re

word = 'Shenanigan'
print(word[0],word[1]) # Get 'S h' in output
print(word[4], word[3]) # Get 'a n' in output
print(word[2:10]) # Get 'enanigan' in output
print(word[0:9:4]) # Get 'Saa' as output

test = '\nvisit the stores xyz.store.in and abc.store.com for getting more RAM. For more info, visit the store...store 1'
print(re.sub('(?<=\.)store(?=\.)', 'shop', test)) # Replace the url to <name>.shop.in
# Remember escape character is '\' NOT '/'. BACKSLASH, NOT the other one!!!

string = 'He said, "Let Us Python"'
string2 = "He said, \"Let Us Python\""
print(f"\nAre both strings stored the same? It's {string==string2}! The string was '{string}' btw...")
# Both the above examples string the same string in two different ways

s1=s2=s3="Hello"
