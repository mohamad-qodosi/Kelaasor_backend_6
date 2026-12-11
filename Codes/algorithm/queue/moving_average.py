from collections import deque

def moving_average(passenger_count, k=3):
    q = deque(maxlen=k)
    for pc in passenger_count:
        q.append(pc)
        if len(q) > k:
            q.popleft()

        print(pc, sum(q) / len(q))

moving_average([10, 18, 20, 26, 19, 5, 10, 20, 50, 30, 35, 1, 36, 40])
