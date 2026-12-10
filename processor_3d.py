from benchmark_data import processors, workloads, compare_processors
from vpython import *

# ==========================================
# NEUROCORE 3D
# Computer Architecture Performance Simulator
# ==========================================

scene = canvas(
    title="NEUROCORE 3D | PROCESSOR INTELLIGENCE SIMULATOR",
    width=1100,
    height=650,
    background=vector(0.015, 0.025, 0.07)
)

scene.caption = """
NEUROCORE 3D
Interactive Computer Architecture Visualization

Champagne Gold: Processor Alpha
Rose Gold: Processor Beta

Moving particles represent illustrative instruction flow.
"""

scene.center = vector(0, 0, 0)
scene.forward = vector(0, -0.35, -1)
scene.range = 13

# Floor
box(
    pos=vector(0, -1.5, 0),
    size=vector(24, 0.15, 12),
    color=vector(0.04, 0.08, 0.15)
)

# Decorative grid
for x in range(-11, 12, 2):
    curve(
        pos=[vector(x, -1.4, -6), vector(x, -1.4, 6)],
        color=vector(0.08, 0.2, 0.3),
        radius=0.012
    )

for z in range(-6, 7, 2):
    curve(
        pos=[vector(-11, -1.4, z), vector(11, -1.4, z)],
        color=vector(0.08, 0.2, 0.3),
        radius=0.012
    )


def create_processor(name, x, processor_color):

    # Motherboard platform
    box(
        pos=vector(x, -0.85, 0),
        size=vector(7, 0.45, 5),
        color=vector(0.08, 0.13, 0.22)
    )

    # Processor base
    box(
        pos=vector(x, -0.48, 0),
        size=vector(4.5, 0.25, 3.5),
        color=vector(0.35, 0.4, 0.48)
    )

    # Main processor chip
    box(
        pos=vector(x, 0, 0),
        size=vector(3.7, 0.8, 2.8),
        color=processor_color,
        emissive=True
    )

    # Silicon surface
    box(
        pos=vector(x, 0.43, 0),
        size=vector(2.9, 0.12, 2.1),
        color=vector(0.12, 0.2, 0.28)
    )

    # Four illustrative processing cores
    core_positions = [
        (-0.7, -0.45),
        (0.7, -0.45),
        (-0.7, 0.45),
        (0.7, 0.45)
    ]

    cores = []

    for index, (cx, cz) in enumerate(core_positions):

        core = box(
            pos=vector(x + cx, 0.65, cz),
            size=vector(0.85, 0.25, 0.65),
            color=processor_color,
            emissive=True
        )

        label(
            pos=vector(x + cx, 1.05, cz),
            text=f"CORE {index + 1}",
            height=10,
            color=color.white,
            box=False,
            opacity=0
        )

        cores.append(core)

    
        # Processor name
    label(
        pos=vector(x, 2.2, 0),
        text=name,
        height=32,
        color=processor_color,
        box=True,
        opacity=0.8
    )


    # Instruction pipeline
    pipeline_labels = ["INPUT", "FETCH", "DECODE", "EXECUTE", "OUTPUT"]

    for index, stage in enumerate(pipeline_labels):

        label(
            pos=vector(x - 3.1 + index * 1.55, -0.05, 2.5),
            text=stage,
            height=10,
            color=processor_color,
            box=False,
            opacity=0
        )

    return cores


# Create two processors
alpha_cores = create_processor(
    "PROCESSOR ALPHA",
    -5,
    vector(0.0, 0.75, 1.0)
)

beta_cores = create_processor(
    "PROCESSOR BETA",
    5,
    vector(0.65, 0.25, 1.0)
)

# Moving instruction particles
particles = []

for index in range(24):

    particle = sphere(
        pos=vector(
            -10 + (index % 12) * 1.7,
            1.5,
            -4 + (index // 12) * 1.5
        ),
        radius=0.09,
        color=color.cyan,
        emissive=True,
        make_trail=False
    )

    particles.append(particle)


# ==========================================
# LIVE BENCHMARK RESULTS PANEL
# ==========================================

selected_workload = "Medium Workload"

benchmark_results, faster_processor = compare_processors(
    selected_workload
)

alpha_time = benchmark_results["Processor Alpha"]
beta_time = benchmark_results["Processor Beta"]

benchmark_panel = label(
    pos=vector(0, 4.2, 0),
    text=(
        "LIVE BENCHMARK RESULTS\n"
        f"Workload: {selected_workload}\n"
        f"Alpha: {alpha_time:.8f} seconds\n"
        f"Beta: {beta_time:.8f} seconds\n"
        f"Faster: {faster_processor}"
    ),
    height=13,
    color=color.white,
    box=True,
    opacity=0.15
)

# Status panel
status = label(
    pos=vector(0, 3.1, 0),
    text="SYSTEM STATUS: INITIALIZING",
    height=17,
    color=color.green,
    box=False,
    opacity=0
)

# Animation
time_value = 0

while True:

    rate(30)

    time_value += 0.035

    # Move instruction particles
    for index, particle in enumerate(particles):

        particle.pos.x += 0.045

        if particle.pos.x > 11:
            particle.pos.x = -11

        particle.pos.y = 1.5 + 0.2 * sin(
            time_value + index
        )

    # Animate processor cores
    for index, core in enumerate(alpha_cores):

        core.opacity = 0.65 + 0.35 * abs(
            sin(time_value * 2 + index)
        )

    for index, core in enumerate(beta_cores):

        core.opacity = 0.65 + 0.35 * abs(
            sin(time_value * 2 + index + 1)
        )

    status.text = (
        "SYSTEM STATUS: PROCESSING INSTRUCTIONS"
        if int(time_value) % 2 == 0
        else "SYSTEM STATUS: CORE ACTIVITY VISUALIZATION"
    )
