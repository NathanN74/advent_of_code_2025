import pandas as pd

input=open('./input.txt', 'r')
joltages=[]

for l in input.readlines():
    l=l.strip('\n')
    l=l.strip(' ')
    l_serie=pd.Series(map(int,list(l))).reset_index(drop=True)
    joltage=''
    index=0
    for i in range(1, 13): 
        window=len(l_serie.iloc[index:])-12+i-1 # we define a window in which we can pick the highest number is still have enough to reach a length of 12
        
        l_window=l_serie.iloc[index:index+window+1] 
        
        if len(l_window)!=0: 
            max_window=l_window.max()
            joltage+=str(max_window) 
            index=l_window[l_window==max_window].index[0]+1 # we keep the index of the picked digit too define the next window
            
        else: # if the window is empty there is as much digit left as needed to reach 12 and we don't have a choice anymore 
            l_str=''.join(l_serie.iloc[index:].apply(lambda x:str(x)))
            joltage+=l_str
    


    joltages.append(int(joltage))

print(sum(joltages))