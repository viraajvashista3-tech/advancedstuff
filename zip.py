x = [1,52,3,18,0,43]
y = ["hi","2","True","0.03","time","numbers"]
z = list(zip(x,y))
print(z)

a = [2,6,72,12,54]
b = [5,3,6,9,5]
for i,d in zip(a,y[::-1]):
    print(i,d)

c = ["Hi","four","maths"]
d = [1,7,19]
e = {c:d for c,d in zip(c,d)}
print(e)
print(e["Hi"])

colours = ["Red","Blue","Green"]
fruits = ["Apple","Blueberry","Guava"]
key = {fruits:colours for fruits,colours in zip(fruits,colours)}
print(key)                      