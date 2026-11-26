from calc.arrays import fill

arr = fill(10, seed=1)
print(arr)


for i in range(len(arr)):
    for j in range(len(arr)):
        if arr[i] < arr[j]:
            arr[i], arr[j] = arr[j], arr[i]
print(arr)