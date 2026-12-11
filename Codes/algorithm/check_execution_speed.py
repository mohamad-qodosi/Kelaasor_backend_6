import random
import time

def slow(xs):
    flag = False
    for x in xs:
        if xs.count(x) > 1:
            flag = True
    return flag

def fast(xs):
    return len(set(xs)) < len(xs)

slow_execution_times = []
fast_slow_execution_times = []
for n in range(1000, 10_001, 1000):
    input_array = []
    for i in range(n):
        input_array.append(int(random.random() * 1_000_000))

    t1 = time.time()
    slow(input_array)
    t2 = time.time()
    slow_execution_times.append(t2 - t1)

    t1 = time.time()
    fast(input_array)
    t2 = time.time()
    fast_slow_execution_times.append(t2 - t1)

print(slow_execution_times)
print(fast_slow_execution_times)