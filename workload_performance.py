
import time

def calculate_workload(n):
    total = 0

    for i in range(n):
        total = total + i * i

    return total


workloads = [100000, 500000, 1000000]
repeats = 3

print("WORKLOAD VS PERFORMANCE EXPERIMENT")
print("-----------------------------------")

for size in workloads:
    times = []

    for run in range(repeats):
        start = time.perf_counter()

        calculate_workload(size)

        end = time.perf_counter()
        times.append(end - start)

    average_time = sum(times) / repeats

    print("Workload size:", size)
    print("Average time:", round(average_time, 6), "seconds")
    print()
