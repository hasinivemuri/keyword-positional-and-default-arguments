#Print v/s Return

'''def add(a,b):
    print(a+b)
add(2,4)'''

'''def add(a,b):
    return a+b
print(add(2,5))'''

'''def cal(a,b):
    c=a+b
    d=a-b
    e=a*b
    print(c)
    print(d)
    print(e)
cal(4,6)'''

'''def cal(a,b):
    c=a+b
    d=a-b
    e=a*b
    return c,d,e
print(cal(2,5))'''


#Keyword & Positional Arguments

'''def Details(id,name,mailid):
    id=10
    name="pooja"
    mailid="pooja@codegnan.com"
    print(id,name,mailid)
Details(id="id",name="name",mailid="mailid")'''


def Details(id,name,mailid):
    print(id,name,mailid)
Details(id="id",name="name",mailid="mailid")
Details(id=20,name="hasini",mailid="h@gmail.com")
Details(id=30,name="lekha",mailid="l@gmail.com")
Details(id=40,name="pavan",mailid="p@gmail.com")
Details("Venu","v@gmail.com",50)
Details(mailid="r@gmail.com",id=60,name="Rithika")

#Default Argument:

'''def Grocery(item,price):
    print("item is %s" %item)
    print("price is %d" %price)
Grocery("Sugar",100)'''


'''def Grocery(item="Rice",price=1500):
     print("item is %s" %item)
     print("price is %d" %price)
Grocery()'''

'''def Grocery(item,price=200):
     print("item is %s" %item)
     print("price is %d" %price)
Grocery("dhal")'''


'''def Grocery(item="oil",price): #ERROR: Non-Default doesnot follow Default 
     print("item is %s" %item)
     print("price is %d" %price)
Grocery(1000)'''











