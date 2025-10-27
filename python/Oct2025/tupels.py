
tupels1=["apple", "banana", "cherry"]

print(type(tupels1))

tupels2=tuple(("apple", "banana", "cherry"))
x=list(tupels2)
x.append("hello")
x.remove("apple")

print(type(tupels2))
print(tupels2[1])
print(tupels2)