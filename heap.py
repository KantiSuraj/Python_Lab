def heapify(maxheap,i,n):
    largest = i
    left = 2*i+1
    right = 2*i+2
    if(left < n and maxheap[left] > maxheap[largest]):
        largest = left
    if(right < n and maxheap[right] > maxheap[largest]):
        largest = right
    if( largest != i):
        maxheap[i], maxheap[largest] = maxheap[largest], maxheap[i]
        heapify(maxheap,largest,n)

maxheap = [1,20,5,65,78,65,42]
n = len(maxheap)

for i in range(n//2-1,-1,-1):
    heapify(maxheap,i,n)
print(maxheap)
