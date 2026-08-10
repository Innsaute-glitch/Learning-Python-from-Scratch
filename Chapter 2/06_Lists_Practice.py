# To store 6 fruits by user in a list one by one

import time

lst = []
while len(lst) <6:
    lst.append(input("Please enter a fruit name: "))
    time.sleep(0.25)
# You can also use . for chaining in python
