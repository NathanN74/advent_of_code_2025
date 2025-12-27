import numpy as np

input=open('./input.txt', 'r')

matrix=[]

for l in input.readlines():
    l=l.strip('\n').strip(' ')

    matrix.append(list(l))

matrix=np.array(matrix)

def is_accessible(matrix,i,j):
    count=0

    if i==0 :
        if j==0:
            neighbors=[               matrix[i,j+1], 
                       matrix[i+1,j], matrix[i+1,j+1] ]
            
        elif j==len(matrix[i])-1:
            neighbors=[ matrix[i,j-1],
                        matrix[i+1,j-1], matrix[i+1,j]]

        else:
            neighbors=[ matrix[i,j-1],                  matrix[i,j+1],
                        matrix[i+1,j-1], matrix[i+1,j], matrix[i+1,j+1]]
    
    elif i==len(matrix)-1:

        if j==0:
            neighbors=[matrix[i-1,j], matrix[i-1,j+1], 
                                    matrix[i,j+1]]

        elif j==len(matrix[i])-1:
            neighbors=[ matrix[i-1,j-1], matrix[i-1,j],
                        matrix[i,j-1]                     ]
            
        else:
            neighbors=[ matrix[i-1,j-1], matrix[i-1,j], matrix[i-1, j+1],
                        matrix[i,j-1],                  matrix[i,j+1]]
            

            

    
    else:
        if j==0:
            neighbors=[ matrix[i-1,j], matrix[i-1, j+1],
                                          matrix[i,j+1],
                        matrix[i+1,j], matrix[i+1,j+1]]
            
        elif j==len(matrix[i])-1:
            neighbors=[ matrix[i-1,j-1], matrix[i-1,j],
                        matrix[i,j-1],                  
                        matrix[i+1,j-1], matrix[i+1,j]]
        
        else:
            neighbors=[ matrix[i-1,j-1], matrix[i-1,j], matrix[i-1, j+1],
                        matrix[i,j-1],                  matrix[i,j+1],
                        matrix[i+1,j-1], matrix[i+1,j], matrix[i+1,j+1]]

    

    for neighbor in neighbors:
        if neighbor=='@':
            count+=1
    
    if count>=4:
        return False
    else:
        return True
    
accessibles=[]
nb_accessibles=1
nb_removed=0
while nb_accessibles!=0:
    accessibles=[]
    nb_accessibles=0
    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            if matrix[i,j]=='@':
                if is_accessible(matrix, i,j):
                    accessibles.append((i,j))
                    nb_accessibles+=1
    for i,j in accessibles:   # for each iteration we change the '@' in '.' to 'remove' them, there iterations as long as there are accessible scrolls 
        matrix[i, j]="."
        nb_removed+=1
    print(nb_accessibles, nb_removed)
    
