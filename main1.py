L = [4,5,1,2,9,7,10,8,67,55,5,23,65,73,90,12]
print("orignal List :", L)
count = 0
for i in L:
    count+= i
avg = count/len(L)
print("sum =", count)
print("average =", avg)
L.sort()
print("smallest element is:", L[0])
print("The Largest element is:", L[-1])
