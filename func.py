#1.Function (Without return)
'''def add():
    a=20
    b=30
    print(a+b)
add()'''
#1.Function (With return)   
'''def add():
    a=20
    b=30
    return a+b
print(add())
n=add()
print(n)'''
#1.positional argument(without return)
'''def sub(a,b):
    print(a-b)
sub(10,5)'''
#1.positional argument(with return)
'''def sub(a,b):
    return(a-b)
print(sub(10,5))'''
#2.Default argument (without return)
'''def details(name="Ram",age=25):
    print(name,"",age)
details()'''
#2.Default argument (with return)
'''def details(name="Ram",age=25):
    return name,"",age
print(details())'''
#3.Keyword argument(without return)
'''def details(a=50,b=5):
    print(a,"",b)
details(a=10,b=20)'''
#3.Keyword argument(with return)
'''def details(a=50,b=5):
    return(a,"",b)
print(details(a=10,b=20))'''
#fn
'''def fn(a,b):
    return a*b
a=fn(a=3,b=4)
print(a)'''
#single star i
'''def reg(*s):
    print(s)
reg("DK",33,33.4,True)'''
#single star ii
'''def reg(*s):
   for i in s:
       print(i,'',end="")
reg("DK",33,33.4,True)'''
#single star (with return)
'''def reg(*s):
    return s
print("PS",22,23.4,True)'''
#double star (without return)
'''def reg(**s):
    print(s)
reg(Name="DK",Age=25)'''
#double star for loop used(without return)
'''def reg(**s):
    for i, j in s.items():
        print(i,"-",j)
reg(Name="Ram",Age=25)'''
#Lamda function
'''a=lambda c,d:c+d
print(a(10,20))'''
'''a=lambda b,c:b+c
print(a(20,20))'''
'''a=lambda *s:s
print(a("dhanu","dhilip","dharnish"))'''
'''a=lambda **s:s
print(a(n="dhanu",s="dhilip",p="dharnish"))'''
#factorial
'''n=int(input("Enter a number:"))
s=1
for  i in range(1,n+1):
    s*=i
print(s)'''









