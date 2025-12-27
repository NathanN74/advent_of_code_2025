from matplotlib.animation import FuncAnimation
import matplotlib.pyplot as plt
import numpy as np

# reading the input file
input_file = open('input.txt', 'r')
position = 50
code = 0
positions = []
codes = []
positions.append(position)
codes.append(code)

for l in input_file.readlines():
    direction = l[0]
    angle = int(l[1:])

    code +=angle//100 # since this time we care about the trajectory we must count every complete revolutions fo the circle

    angle=angle%100

    if direction == 'R':
        position += angle

    elif direction == 'L':

        if angle >position:

            if position!=0: # we now count every time the dial goes through 0 when moving left but not if it is initially on zero
                code +=1

            position += 100- angle
            
        else:
            position-=angle
            

    if position!=100: # we don't want to count twice when the dial goes on zero modulo 100
        code +=position//100  # we count every revolution of the circle

    position = position % 100
    
    if position==0: # case omimitted when counting revolutions
        code+=1
   

    positions.append(position)
    codes.append(code)

input_file.close()


print('Code final:', code)

