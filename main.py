a=['ganesh','kiran']
b=['anjali','priya']
count=0
new={}
max=0
second=0
for i in a:
    count+=1
    if i in new:
        new[i]+=1
    else:
        new[i]=1
    if len(a)>max:
        second=max
        max=len(a)
    elif len(a)>second and second!=max:
        second=len(a)