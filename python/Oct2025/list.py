#python list

mylist=["banana","ankesh","apple","cat","tiger","india"]
print(mylist)
print(len(mylist))
list1=["india","pakistan","america"]
list2=[1,3,4]
list3=[True,False,True,False]
list4=["ankesh",True,3,5,False,]

print(type(mylist))
print(type(list1))
print(type(list2))
print(type(list3))
print(type(list4))

list5=list(("ankesh","padvi"))
print(list5)

#access list items

list6=["apple","banana","ankesh","padvi"]
print(list6[1])
print(list6[-1])
print(list6[2:])
print(list6[2:5])
print(list6[:3])

if "ankesh" in list6:
    print("yes Ankesh Name is exist")

if "kalu" in list6 :
    print("yes this name is exist")
else:
    print("no this name is not exist")


#chenge list 

list7=["ankesh","banana","india"]
list7[1]="tigar"
list7[1]="banana"
list7[2]="padvi"
list7[0]="padvi"
list7.insert(1,"hello world")
list7.insert(1,"my name is ankesh")
print(list7)

# add list

list8=["ankesh ","padvi","anky"]
list8.append("hello world")
list8.append("banana")
#romevee list

list8.remove("banana")
list8.append("banana")
list8.pop(1)
list9=[]

#del list8


list8.sort()
print(list8)
