from solve.sorting import bubble_sort, insertion_sort, selection_sort, counting_sort, quick_sort, merge_sort, heap_sort
from solve.arrays import fill_array
from solve.selection import statistic
from solve.equations import solve_quadratic
import time

lst = fill_array(7000, -1000000, 10000000)
print(len(lst))

#def func(f):
 #   arr= lst.copy()


#func(bubble_sort)
#func(insertion_sort)
#func(selection_sort)
#func(counting_sort)
#func(quick_sort)
#func(merge_sort)
#func(heap_sort)

start = time.perf_counter()
print(statistic(lst.copy(), 1))
print(statistic(lst.copy(), 6999))

start = time.perf_counter() - start
print(statistic, start)
res = solve_quadratic(1, 2 , -3)
print(res)