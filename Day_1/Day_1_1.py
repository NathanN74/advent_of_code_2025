from matplotlib.animation import FuncAnimation
import matplotlib.pyplot as plt
import numpy as np

# readibg the input
input_file = open('input.txt', 'r')
position = 50
code = 0


for l in input_file.readlines():
    # extracting featureq
    direction = l[0] 
    angle = int(l[1:])
    
    # there 100 possible positions, so every postion must expressed modulo 100
    angle=angle%100

    if direction == 'R':
        position += angle

    elif direction == 'L':

        position += 100- angle # for the first part we only car about the final position, not the trajectory
            
    
    position = position % 100 
    
    if position==0:
        
        code+=1
    
   

input_file.close()

print('Code final:', code)

