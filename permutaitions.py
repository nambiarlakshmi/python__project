from itertools import permutations

def find(arr):
    return list(permutations(arr))

a = [1,2,3,]
print(find(a))