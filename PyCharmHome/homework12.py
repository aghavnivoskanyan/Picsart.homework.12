#1
res=[num**2 for num in range(20) if num%2==0]
print(res)

#2
res=[x if x%2==0 else 0 for x in range(20)]
print(res)

#3
ls=['a', 'b', 'c']
dc={x:len(x) for x in ls}
print(dc)

#4
dc={'armen':6, 'anahit':8, 'emilia':3}
dc1={name:grade for name, grade in dc.items() if grade>4 }
print(dc1)

#5
nums=[1,5,8,1,5,3]
st={num for num in nums}
print(st)

#6
nums=[1,5,-8,1,5,-7]
res=[num if num>=0 else abs(num) for num in nums]
print(res)