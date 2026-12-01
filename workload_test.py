import time

workloads = [100000, 1000000, 10000000]

for size in workloads:
    times = []

    for run in range(3):
        start = time.perf_counter()

        total = 0
        for i in range(size):
            total += i * i

        end = time.perf_counter()
        duration = end - start
        times.append(duration)

        print(f"Workload: {size}, Run: {run + 1}")
        print(f"Execution time: {duration:.6f} seconds")

    average = sum(times) / len(times)
    print(f"Average time: {average:.6f} seconds")
    print("-" * 40)
