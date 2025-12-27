input= open('input.txt', 'r')
input=input.readline()
input=input.split(',')

trash=[]

for l in input:
    l=l.split('-')
    for i in range(int(l[0]), int(l[1])+1):
        id=str(i)
        if id[0]=='0':
            trash.append(id)
        if len(id)%2==0: # pattern can only be reapeated id the length of the id is even, then the pattern's length is half the id length
            if id[:len(id)//2]==id[len(id)//2:]: 
                trash.append(id)
                
sum=0
for x in trash:
    x=int(x)
    sum+=x
print(sum)
