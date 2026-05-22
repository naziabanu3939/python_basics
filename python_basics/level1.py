l=[]
for i in range(2000, 3201):
    if (i%7==0) and (i%5!=0):
        l.append(str(i))

print(','.join(l))

# factorial of a number
def fact(x):
    if x == 0:
        return 1
    return x * fact(x - 1)

x=int(input())
print(fact(x))

# test taking input
str1= str(input())
print(str1)

#string split
values=raw_input()
l=values.split(",")
t=tuple(l)
print(l)
print(t)