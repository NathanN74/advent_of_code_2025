input= open('test.txt', 'r')
input=input.readline()
input=input.split(',')

def is_invalid(s):
    if s[0]=='0':
        return True
    
    n=len(s)
    for pattern_size in range(1,n):

        if n%pattern_size!=0: # we seek a pattern reapeated along the whole length of the id 
            continue
        
        repeats=n//pattern_size

        if repeats<2: # we seek at least two repetitions
            continue
        
        is_invalid=True
        pattern=s[:pattern_size]

        for i in range(0, n, pattern_size):
            is_invalid=is_invalid and (s[i:i+pattern_size]==pattern) # when one equation is false the whole case is false

        if is_invalid:
            return is_invalid # considering the small length I hypothesized that, when possible, there was only one possible reapeated pattern 
        
    return False

trash=[]
for l in input:
    l=l.split('-')
    l=list(map(int, l)) # getting two int to define the range
    print(l)
    for id in range(l[0], l[1]+1):
        if is_invalid(str(id)):
            trash.append(id)
print(sum(trash))


