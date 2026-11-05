"""
even_count=0
odd_count=0
even_no=[]
odd_no=[]
no=[12,3,4,6,11,33,553,22,55,34,-2,-11,-33]
for i in no:
    if i %2==0 :
        even_no.append(i)
        even_count=even_count+1
    if i %2==1:
        odd_no.append(i)
        odd_count=odd_count+1
print("even no:",even_no)
print("even count:",even_count)
print("odd_no:",odd_no)
print("odd_count:",odd_count)

positive_no=[]
negative_no=[]
zero=[]
no=[1,3,4,2,6,7,4,0,9,0,0,-3,-6,-7]
for  i in no:
    if i >0:
        positive_no.append(i)
    elif i <0:
        negative_no.append(i)
    elif i==0:
        zero.append(i)
print("positive:",positive_no)
print("negative:",negative_no)
print("zeros:",zero)

pas=[]
fail=[]
no=[56,76,98,23,43]
for i in no:
    if i >50:
        pas.append(i)
    else:
        fail.append(i)
print("passes:",pass)
print("fail:",fail)


for i in range(1,4):
    name=input("name:")
    paas=input("password:")
   
    if name =="vishnu" and pass=="1234":
        print("both name and pass matched ")
        
        locked_folder=input("password to view locked pictures: ")
        
        if locked_folder=="1234":
            print("this is your picture")
            break
        else:
            
            print("wrong password for locked folder")
    else :
        print("attempt:",i,"failed")
        print("name and password are both wrong check it properly")

no=[33,44,22,66,77,99,12]
larg=no[0]
small=no[0]
for i in no :
    if i >larg:
        larg=i
    if i <small:
        small=i
print("largest:",larg)
print("smallest:",small)


no=12345

count=0
while no>0:
    no=no//10
    
    count=count+1
print(count)

a=12345
sum=0
while a>0:
    digit=a%10
    sum=sum+digit
    a=a//10
print(sum)

a=54321
count=0
while a>0:
    digit=a%10
    count=count*10+digit
    a=a//10
print(count)


a="vishnudurga"
str=""
for i in a:
    str=i+str
print(str)


a=121
pal=121
count=0
while a>0:
    digit=a%10
    count=count*10+digit
    a=a//10
if pal==count:
    print("pal_no")
print(count)

a="madam"
pal="madam"
str=""
for i in a:
    str=i+str
print(str)
if pal==str:
    print("pal_str")


    a=[1,2,3,9,4,5,6,7,8,]
larg=a[0]
for i in a:
    if i >larg:
        larg=i
    else:
        print("smallest nos:",i,end=" " )
print("largest:",larg)

a=12345
sum=1
while a>0:
    digit=a%10
    sum=sum*digit
    a=a//10
print(sum)

a=14
while a>0:
    a=a-2
if a==0:
    print("even")
else:
    print("odd")

    
a=17
i=2
while i<10:
    if a%i==0:
        print("not prime")
        break
    i=i+1
else:
    print("prime")  



a=17
for i in range(1,10):
    if a%i==0:
        print("not prime",i)
else:
        print("prime",a)     

        

for i in range(1,10):
    for n in range(2,i):
        if i %n==0:
            print("not prime:",i)
            break
    else:
            print("prime:",i)

            
                          
fact=1
a=1
while a<6:
    fact=fact*a
    a=a+1
print(fact)



a=0
b=1
c=0
while c<10:
    new=a+b
    a=b
    b=new
    c=c+1
    print(a,end=" ")

no=[1,5,3]
sum=0
for i in no:
    sum=sum+i**3
print(sum)


no=[1,2,4,3,5,6]
larg=0
second=0
for i in no:
    if i >larg:
        second=larg
        larg=i
print(larg)
print(second) 

no=[1,2,4,3,5,6]
a= float('inf')
b= float('inf')
c= float('inf')
for i in no:
    if i <a:
        b=a
        a=i
    elif i <b:
        b=i
    elif i<c:
        c=i
print(a)
print(b)
print(c)

a=[1,2,1]
dup=[]
for i in a:
    if i not in dup:
        dup.append(i)
        print(i)
    else:
        print(i) 

        

no=[1,2,3,4,1,2,1,2,3,1,2,3]
count={}
for i in  no:
    if i in count:
        count[i]=count[i]+1
    else:
        count[i]=1
    
print(count)

for i in count:
    if count[i]==1:
        print(i)

        
          
a=[1,2,3,4,5,6,7,9]
b=max(a)
original=0 
for i in range(1,b+1):
    original=original+i
actual=0
for i in a:
    actual=actual+i
missing=original-actual
print(missing)



a=[1,2,3,5]
b=max(a)
formula = b*(b+1)//2
scutal=sum(a)
missing=formula-scutal
print(missing)

a=[1,3,5,7]
for i in range(1,7+1):
    if i not in a:
        print(i)

        
          
            
######################################################################3333########### string

a="python"
b=0
for i in a:
    b=b+1
print(b)              
  
a="l lov u "
b=a.split()
c=0
for i in b:
    c=c+1
print(c)

name="pragadheesh"
vowel=0
conconent=0
for i in name:
    if i in "aeiou":
        
        vowel=vowel+1
    else:
        conconent=conconent+1
print(vowel)
print(conconent)



a="pyTHon"
b=0
c=0
u=[]
l=[]
for i in a:
    if i == i.upper():
        b=b+1
        u.append(i)
        
    elif i ==i.lower():
        c=c+1
        l.append(i)
        
print(b)
print(c)
print(u,b)
print(l,c)



a="l lov u"
count=0
app=[]
for i in a:
    if i == " ":
        count=count+1
        app.append(i)
print(count)
print(app)
  
  
txt="hi@#"
a=0
b=0
for i in txt:
    if not i.isalpha() and not i.isdigit():
        a=a+1
    else:
        b=b+1
print(a)
print(b)


a="l lov u"
b=0
c=[]
for i in a:
    if i!=" ":
        c.append(i)
        b=b+1
print("".join(c))
print(b)
print(c)


a="i lov u "
x=""
for i in a:
    if i !=" ":
        x=x+i
print(x)
    


no=[1,3,"s","r",2.3,4.3,True,False]
count={"int":0, "str":0,"float":0,"bool":0}
for i in no:
    if isinstance(i,int):
        count["int"]=count["int"]+1
    if isinstance(i,str):
        count["str"]=count["str"]+1
print(count)

for i,v in count.items():
    print(i,v)



     
  """
"""
############################################################################################


txt="banana"
result=""
for i in txt:
    if i=="a":
        result=result+"o"

    else:
        result=result+i
print(result)


txt="banana"
count={}
for i in txt:
    if i in count:
        count[i]=count[i]+1
    else:
        count[i]=1
print(count)

for i in count:
    if count[i]>2:
        print(i,count[i])


a="banana"
count={}
for i in a:
    if i in count:
        count[i]=count[i]+1
    else:
        count[i]=1
print(count)

for i in count:
    if count[i]==1:
        print(i)
    if count[i]>1:
        print(i)

for i in a:
    if  count[i]==1:
        print(i)
        

if count[i]>1:
        print("first repeting:",i)
        break

txt="l lov u"
a=txt.split()
result=""
for i in a:
    result=i+result
print(result)    




a="aaabbccccdaa"
pre=""
result=""
count=0
for i in a:
    if i==pre:
        count=count+1
    else:
        if pre!="":
            result=result+pre+str(count)
        pre=i
        count=1
result=result+pre+str(count)
print(result) 

###########################################################################################
"""

"""
import pandas as pd 
import numpy as np 
import seaborn as sns

a=pd.read_csv("Sales Transactions-2019.csv")
print(a.to_string())
data=a.copy()
print(data.shape)

data=data.drop_duplicates()

print(data.duplicated().sum())
data=data.replace(r"^\s*$",np.nan,regex=True)
data=data.dropna()
print(data.isnull().sum())
col=["Qty","Rate","Gross","Disc","Voucher Amount"]
a=["Voucher","Party","Product"]
data[col]=data[col].replace(",","",regex=True).apply(pd.to_numeric)
data[a]=data[a].astype(str)
for   i in data.columns:
    print(i,"--",data[i].unique()[:3])

print(data.dtypes)

a=data.groupby("Party")["Voucher Amount"].sum().sort_values(ascending=True)
print(a[a >57975.0])


b=data[data["Rate"]>50].groupby("Party")["Voucher Amount"].sum()
print(b.head(3))

c=data[data["Rate"]>50].groupby("Party")[["Voucher Amount","Qty"]].sum()

print(c[c["Voucher Amount"]>50].head(2))

a=data.pivot_table(index=["Party"],values=["Rate","Voucher Amount"]
                   ,aggfunc={"Rate":"sum","Voucher Amount":"mean"},fill_value=0)
print(a)
print(a[a["Rate"]>150.00 ]["Rate"].head(5).sort_values(ascending=False).value_counts())



import numpy as np

a=np.array([[1,2,3],[5,6,7]])
print(np.mean(a))
print(np.max(a))
print(np.argmax(a))
print(np.median(a))
print(a.flatten())
print(np.sort(a))
print(np.argsort(a))
print(np.linspace(1,20,5))
print(np.arange(1,20,2))

c=np.array([
    [[2,3,4],[2,3,4],[4,53,3]],
       [[2,3,4],[2,3,4],[4,53,3]]
])
print(c[1][0])

aaa=[1,2,3,4,5,6,7,8]
print(aaa[:2])
print(aaa[2:])
print(aaa[-2:])
print(aaa[::-1])

np.random.seed(20)
print(np.random.rand(1,1))
print(np.random.randn(2,2))
print(np.random.randint(1,100))

print(aaa[:66])
print(aaa[:-2])



c=np.array([[[2,3,4],[2,3,4],[4,53,3]]])
print(c[0][0])
print(np.zeros((1,2)))
print(np.ones((2,4)))
print(np.argsort(a))


cc=np.array([[1,2],[2,3]])
print(cc)
n=cc.flatten()
print(n)
r=n.reshape(2,2)
print(r)
"""
import seaborn as sns
import numpy as np
from matplotlib import pyplot as plt
get=sns.get_dataset_names()
print(get)
fight=sns.load_dataset("flights")
tips=sns.load_dataset("tips")
print(tips)
print(tips.columns)

two=sns.scatterplot(data=tips,x="total_bill",y="tip")
plt.show()
