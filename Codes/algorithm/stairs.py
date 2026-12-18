from functools import lru_cache
import time

@lru_cache(maxsize=None)
def stairs_path_count(n):
    if n == 1:
        return 1
    if n == 2:
        return 2
    return stairs_path_count(n - 1) + stairs_path_count(n - 2)

def stairs_path_count_dp(n):
    table = [0, 1, 2]
    for i in range(3, n + 1):
        table.append(table[i - 1] + table[i - 2])
    return table[n]

for i in range(1, 100):
    t1 = time.time()
    stairs_path_count_dp(i)
    t2 = time.time()
    print(i, t2 - t1)
