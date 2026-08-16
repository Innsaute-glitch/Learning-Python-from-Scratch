# Importing the dependencies
import re
import math

def give_valid_output(prompt, num):
    while True:
        try:
            user_input = input(prompt)
        except KeyboardInterrupt:
            raise
        answer = re.findall(r'(?<![\w./])-?\d+(?:[./]\d+)?(?![\w/]|\.\d)', user_input)
        if len(answer) == num:
            return answer
        else:
            print("Invalid Input data detected. Please try again")

def validate(X1,Y1,X2,Y2,X3,Y3):
    a = ((X1-X2)**2 + (Y1-Y2)**2)**(1/2)
    b = ((X2-X3)**2 + (Y2-Y3)**2)**(1/2)
    c = ((X1-X3)**2 + (Y1-Y3)**2)**(1/2)
    return math.isclose(a+b,c) or math.isclose(a+c,b) or math.isclose(b+c,a)

def get_proper_float(value):
    if re.search('/', value):
        val1, val2 = re.split('/', value)
        val1 = int(val1)
        val2 = int(val2)
        return float(val1/val2)
    else:
        return float(value)

try:
    x1, y1 = give_valid_output("X and Y coordinates of point 1 are: ",2)
    x2, y2 = give_valid_output("X and Y coordinates of point 2 are: ",2)
    x3, y3 = give_valid_output("X and Y coordinates of point 3 are: ",2)
    x1 = get_proper_float(x1)
    y1 = get_proper_float(y1)
    x2 = get_proper_float(x2)
    y2 = get_proper_float(y2)
    x3 = get_proper_float(x3)
    y3 = get_proper_float(y3)
    if validate(x1,y1,x2,y2,x3,y3):
        print("\n>>> Verdict: The points form a straight line!")
    else:
        print("\n>>> Verdict: The points don't form a straight line!")
except KeyboardInterrupt:
    print()
    print("KeyBoardInterrupt detected - Exiting the script...")

# A more advanced version (M2), Using eqn of line to check collinear-ity of all the provided points is published as a seperate repo :)
