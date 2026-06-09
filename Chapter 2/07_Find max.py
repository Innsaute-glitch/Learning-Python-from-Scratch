# Making a max and min function

import random
lst = [random.randint(0, 40) for i in range(10)]
print(lst)

def maximum(lst):
    """Fnds the max number from the list"""
    grt = lst[0]
    for i in lst[1:]:
        if i>grt:
            grt = i
    return grt
print("maximum:", maximum(lst))

def minimum(lst):
    """Fnds the min number from the list"""
    grt = lst[0]
    for i in lst[1:]:
        if i<grt:
            grt = i
    return grt
print("minimum:", minimum(lst))

def sum(lst):
    """Fnds the sum of the list"""
    a = 0
    for i in lst:
        a += i
    return a
print("sum:", sum(lst))