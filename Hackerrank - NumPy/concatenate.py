import numpy

n, m , p = map(int, input().split())

a1 = []
a2 = []
for _ in range(n):
    a1.append(list(map(int, input().split())))
    
for _ in range(m):
    a2.append(list(map(int, input().split())))


print(numpy.concatenate((numpy.array(a1), numpy.array(a2)), axis = 0))
