
import matplotlib.pyplot as plt

print("=" * 55)
print(" COMPUTER ARCHITECTURE PERFORMANCE BENCHMARK SIMULATOR")
print("=" * 55)

# STEP 1: Get processor details

processors = []

for i in range(2):
    print("\nEnter details for Processor", i + 1)

    name = input("Processor name: ")

    clock = float(input("Clock rate (GHz): "))

    while True:
        try:
            cpi = float(input("CPI: "))
            if cpi > 0:
                break
            print("Please enter a value greater than 0.")
        except ValueError:
            print("Please enter a valid number.")

    processors.append({
        "name": name,
        "clock": clock,
        "cpi": cpi
    })

# STEP 2: Define benchmark workloads

workloads = {}

print("\nEnter benchmark workload details:")

for i in range(3):
    instruction_count = int(
        input(f"Enter instruction count for Workload {i + 1}: ")
    )

    workloads[f"Workload {i + 1}"] = instruction_count

# STEP 3: Calculate performance

results = {}

print("\n========== PERFORMANCE RESULTS ==========")

for processor in processors:

    name = processor["name"]
    clock_rate = processor["clock"] * 1_000_000_000
    cpi = processor["cpi"]

    execution_times = []

    print("\nProcessor:", name)

    for workload, instruction_count in workloads.items():

        execution_time = (
            instruction_count * cpi
        ) / clock_rate

        execution_times.append(execution_time)

        print("\n", workload)
        print("Instruction Count:", instruction_count)
        print("CPI:", cpi)
        print("Clock Rate:", processor["clock"], "GHz")
        print("Execution Time:", round(execution_time, 6), "seconds")

    results[name] = execution_times

# STEP 4: Generate comparison chart

# STEP 4: Compare processor performance

print("\n========== FINAL COMPARISON ==========")

total_times = {}

for name, times in results.items():
    total_times[name] = sum(times)
    print(name, "Total Execution Time:", round(sum(times), 6), "seconds")

fastest_processor = min(total_times, key=total_times.get)

print("\nFaster Processor:", fastest_processor)
print("Based on total execution time across all workloads.")

workload_names = list(workloads.keys())

x = range(len(workload_names))

for name, times in results.items():
    plt.plot(
        x,
        times,
        marker="o",
        label=name
    )

plt.xticks(x, workload_names)
plt.xlabel("Benchmark Workloads")
plt.ylabel("Execution Time (seconds)")
plt.title("Processor Performance Comparison")
plt.legend()
plt.grid(True)

plt.savefig("performance_chart.png")

print("\nChart saved as performance_chart.png")

plt.show()

print("\nSIMULATION COMPLETED!")