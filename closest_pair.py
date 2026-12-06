def find(arr):
    x = 99999999
    y = 99999999
    pairs = []
    for i in range(len(arr)):
        for j in range(i+1, len(arr)):
            if abs(arr[i][0] - arr[j][0]) + abs(arr[i][1] - arr[j][1]) < x + y:
                x =abs(arr[i][0] - arr[j][0])
                y = abs(arr[i][1] - arr[j][1])
                pairs.clear()
                pairs.append(arr[i])
                pairs.append(arr[j])
    return pairs

a = [[1,2], [3,6], [0,2], [4,6], [3,8]]
print(find(a))
