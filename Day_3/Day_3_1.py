input=open('./input.txt', 'r')
joltages=[]

for l in input.readlines():
    max=0
    l=l.strip('\n').strip(' ')
    for i in range(len(l)):
        for j in range(i+1,len(l)): # with only 2 batteries we can just check all other possible batteries with brut force
            if l[i] and l[j]: 
                joltage=int(l[i]+l[j])
                if joltage>max:
                    max=joltage

    joltages.append(max)

print(sum(joltages))