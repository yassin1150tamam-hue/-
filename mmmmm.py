import random 

print(""" 
welcome to 'whose wallest' 
you will give me a list of names, and i will pick a person to pay  
if you are ready, enter the names separated by a coma 
""") 

name=input().lower() 

name5= name.split (',')  
lenght = len(name5) -1
random5=random.randint(0,lenght)
r= name5[random5] 
print(f'please want you [{r}] push')
 
