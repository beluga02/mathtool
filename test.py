from calc.arrays import fill
import time

arr = fill(10000, seed=1)
# print(arr)

from calc.sorting import quick, merge, heap

def new_func(fun):
    c = arr.copy()
    t = time.perf_counter()
    fun(c)
    t1 = time.perf_counter() - t
    print("function: ", fun)
    print("time: ", t1)


# a = arr.copy()
# b = arr.copy()


# t = time.perf_counter()
# quick(a)
# t1 = time.perf_counter() - t
# print(t1)

# t = time.perf_counter()
# merge(b)
# t1 = time.perf_counter() - t
# print(t1)

new_func(heap)
new_func(quick)
new_func(merge)


# def fun()
# print(merge(arr))
# print(heap(arr))



# for i in range(len(arr)):
#     for j in range(len(arr)):
#         if arr[i] < arr[j]:
#             arr[i], arr[j] = arr[j], arr[i]
# print(arr)

