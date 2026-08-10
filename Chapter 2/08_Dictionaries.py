# Defining my first dictionary:
marks = {
    "Harry": 100,
    "Elara": 25,
    "Sebas": 99,
}
name = "Elara"

print(f'The marks of {name} are: ', marks[name], f"and the type of the data is: {type(marks)}")

print(marks.items()) # Gives value pairs in tuples
print(marks.keys()) # Gives 'keys' - which are names in this case
print(marks.values()) # Gives values of the said keys (marks in this case)
print("---")

# A loop example to run the same:
# for key, value in marks:
# # This will give an error as python sees 'Harry' as a string. 'key' and 'value' are two variables to fill "H', 'a', 'r', 'r', and 'y'. This gives error cuz there are too many values but too less variables. Same error as if u try a, b = [1,2,3,]
#     print(key, "scored", value)
for key, value in marks.items():
    print(key, "scored", value)

# Updating the marks as dictionaries are mutable:
marks.update({"Harry": 98, "Renu": 90}) # Updates Harry's marks to 98 and since Renu doesn't exist, it adds an entry for Renu
print("---\nNew Marks are:")
for key, value in marks.items():
    print(key, "scored", value)

# print(marks.get("Harry"))
# print(marks["Harry"])
 # These two may seem the same, but the difference is that first one will return a "None' if value doesn't exist, while the second one will return an error if the value doesn't exist. This can be tested if u replace "Harry" with smth like "Steel"
