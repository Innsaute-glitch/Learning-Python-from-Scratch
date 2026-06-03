import os # Use this to Import os
directory_contents = os.listdir ('.')
print("---Files and Folders in this Directory---") # Some Decoration to add
for item in directory_contents:
    print(item)