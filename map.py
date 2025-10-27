list1 = [1,5,3,7,6,8,4,2]
list2 = [4,2,11,53,14,9,5]
x = map(lambda x,y:x+y,list1,list2)
print("The sum of these 2 lists are:",list(x))
list3 = [1,2,3,4,5,6,7,8,9]
def square(z):
    return z*z
a = list(map(square,list3))
print("The square is:",a)
list4 = [5,3,18,402,51,43,189604,12341235]
b =[c for c in list4 if c%2 != 0]
print(b)