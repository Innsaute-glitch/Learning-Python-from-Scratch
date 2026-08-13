# # Some stuff to keep in mind:
# 1. Use a colon after an if, elif or else block - Compulsary!!
# 2. Use statements indented with a 'tab' inside the blocks, and keep the use of 4 spaces or tabs consistent - or it will throw an error!
# 3. The script propogates one by one. Fire, the first block is verified. If it's false, then the next, and so on...
# 4. if-else statements can be nested. The nesting can be as long as program demands.
# 5. An example to keep in mind! 10 != 20 != 10 is True, even if 10 != 10 is false...
# 6. Use logic operators like 'and', 'or' or 'not' when complex logic is needed.

# Conditional expressions:
# Pyrhon supports expressions like <exp1> if <condition1> else <condition2> (These can also be nested)
# For example:
# wt = -1
# print('Obese' if wt > 85 else 'Hefty' if wt > 60 else 'prim')

# Python also has built in all() and any() for use instead of and and or, tho just use and/or to build good habits
# 'Pass' is used when you want nothing to happen upon the fulfillment of a specific condition.

# Practice Question: Check if three lengths can be the side of a triangle:
import time
CURSOR_UP = '\033[1A'
CLEAR = '\x1b[2K'
CLEAR_LINE = CLEAR + CURSOR_UP

def side_check(x,y,z):
    return x+y >= z

def valid_num(prompt):
    while True:
        answer = input(prompt)
        try:
            answer = float(answer)
            if answer > 0:
                return answer
            elif answer == 0:
                print("The input can not be 0. PLease enter a positive number")
                time.sleep(1)
                print(CLEAR_LINE*3)
            else:
                print(f"The provided number should not be {answer}, which is a negative integer. Please try again in 1 second")
                time.sleep(1)
                print(CLEAR_LINE*3)
        except:
            print("This is not a valid integer. Please try again in 1 second")
            time.sleep(1)
            print(CLEAR_LINE*3)

side1 = valid_num("Enter side 1: ")
side2 = valid_num("Enter side 2: ")
side3 = valid_num("Enter side 3: ")
if side_check(side1, side2, side3) and side_check(side1, side3, side2) and side_check(side2, side3, side1):
    print("\n>>> Verdict: This is a valid triangle")
else:
    print("\n>>> Verdict: This is not a valid triangle")
