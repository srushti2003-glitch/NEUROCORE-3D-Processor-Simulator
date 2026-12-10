
# NEUROCORE 3D - Benchmark Calculation Engine

processors = {
    "Processor Alpha": {
        "clock_speed": 3.2,
        "cpi": 2.0
    },
    "Processor Beta": {
        "clock_speed": 2.8,
        "cpi": 1.5
    }
}

workloads = {
    "Light Workload": 1000000,
    "Medium Workload": 5000000,
    "Heavy Workload": 10000000
}


def calculate_execution_time(instruction_count, cpi, clock_speed):
    """
    Execution Time = (Instruction Count x CPI) / Clock Rate
    """

    clock_rate_hz = clock_speed * 1_000_000_000

    execution_time = (
        instruction_count * cpi
    ) / clock_rate_hz

    return execution_time


def compare_processors(workload_name):

    instruction_count = workloads[workload_name]

    results = {}

    for name, specifications in processors.items():

        time_taken = calculate_execution_time(
            instruction_count,
            specifications["cpi"],
            specifications["clock_speed"]
        )

        results[name] = time_taken

    faster_processor = min(results, key=results.get)

    return results, faster_processor
