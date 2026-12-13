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

#7
def func(start, end):
    current=start
    while current<=end:
        yield current
        current+=1
for num in func(4,7):
    print(num)

#8
def fibonacci():
    a, b = 0, 1
    while True:
        yield a
        a,b = b, a+b
gen=fibonacci()
for _ in range(6):
    print(next(gen))

#9
def func(num):
    current=num
    while current>=0:
        yield current
        current-=1
for x in func(5):
    print(x)

#10
def func(num):
    i=1
    while True:
        yield num*i
        i+=1
gen=func(4)
for i in range(4):
    print(next(gen))

#11
def func():
    total=0
    while True:
        x=yield total
        total+=x
gen=func()
next(gen)
print(gen.send(5))
print(gen.send(3))
print(gen.send(11))

#12
def my_map(func, iterable):
    for x in iterable:
        yield func(x)
print(list(my_map(abs,[-2, -1, 0, 1, 2] )))

#13
def my_filter(func, iterable):
    for x in iterable:
        if func(x):
            yield x
def is_positive(x):
    return x>0
print(list(my_filter(is_positive, [-2, -1, 0, 1, 2])))

#14
def my_enumerate(iterable, optional_starting_index):
    i=optional_starting_index
    for x in iterable:
        yield (i,x)
        i+=1
print(list(my_enumerate([-2, -1, 0, 1, 2],1)))

#15
def my_zip(*iterables):
    min_lenght = min(len(x) for x in iterables)
    for i in range(min_lenght):
        yield tuple(x[i] for x in iterables)
print(list(my_zip([1, 2, 3], ['a', 'b', 'c'])))

