L = [4,5,1,2,9,7,10,8]
print('Original List:',L)
sum = 0
min_number = L[0]
max_number = L[0]
for i in L:
    sum += i
    if i < min_number:
        min_number = i
    if i > max_number:
        max_number = i
    
avg = sum/len(L)
print('sum =', sum)
print('average =', avg)
# L.sort()
print('the smallest number in the list is:', min_number)
print('the largest number in the list is:', max_number)