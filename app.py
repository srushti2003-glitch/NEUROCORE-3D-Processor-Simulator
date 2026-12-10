
import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import numpy as np
import math

from benchmark_data import (
    processors,
    workloads,
    compare_processors
)

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="NEUROCORE 3D",
    page_icon="⚡",
    layout="wide"
)

# ---------------- DESIGN ----------------


st.markdown("""
<style>

.stApp {
    background: #101014;
    color: #E0DAD2;
}

section[data-testid="stSidebar"] {
    background: #1B1A20;
}

h1, h2, h3 {
    color: #E0DAD2 !important;
}

.metric-card {
    background: linear-gradient(145deg, #1B1A20, #29282D);
    border: 1px solid #51433D;
    padding: 20px;
    border-radius: 14px;
}

.small-label {
    color: #B89A78;
    font-size: 13px;
}

div[data-testid="stMetric"] {
    background: linear-gradient(145deg, #1B1A20, #29282D);
    border: 1px solid #51433D;
    border-radius: 14px;
    padding: 18px;
}

div[data-testid="stMetricLabel"] {
    color: #B89A78;
}

div[data-testid="stMetricValue"] {
    color: #E0DAD2;
}

</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------

st.markdown(
    "<h1>NEUROCORE <span style='color:#20D9FF'>3D</span></h1>",
    unsafe_allow_html=True
)

st.caption(
    "COMPUTER ARCHITECTURE | PERFORMANCE INTELLIGENCE LAB"
)

st.divider()

# ---------------- 3D PROCESSOR VISUALIZATION ----------------

st.subheader("3D Processor Architecture")

def add_cpu_box(fig, cx, cy, cz, sx, sy, sz, color_hex, name):
    x = [cx-sx/2, cx+sx/2]
    y = [cy-sy/2, cy+sy/2]
    z = [cz-sz/2, cz+sz/2]

    vertices = [
        (x[0], y[0], z[0]), (x[1], y[0], z[0]),
        (x[1], y[1], z[0]), (x[0], y[1], z[0]),
        (x[0], y[0], z[1]), (x[1], y[0], z[1]),
        (x[1], y[1], z[1]), (x[0], y[1], z[1])
    ]

    faces = [
        (0,1,2), (0,2,3), (4,5,6), (4,6,7),
        (0,1,5), (0,5,4), (1,2,6), (1,6,5),
        (2,3,7), (2,7,6), (3,0,4), (3,4,7)
    ]

    fig.add_trace(go.Mesh3d(
        x=[v[0] for v in vertices],
        y=[v[1] for v in vertices],
        z=[v[2] for v in vertices],
        i=[f[0] for f in faces],
        j=[f[1] for f in faces],
        k=[f[2] for f in faces],
        color=color_hex,
        opacity=0.9,
        name=name,
        showscale=False
    ))

fig = go.Figure()

for name, x, color in [
    ("PROCESSOR ALPHA", -3.7, "#B89A78"),
    ("PROCESSOR BETA", 3.7, "#B77B82")
]:

    add_cpu_box(
    fig, x, 0, -0.55,
    5.2, 4.2, 0.25, "#29282D", name
)

    add_cpu_box(
        fig, x, 0, 0,
        3.5, 3.0, 0.55, color, name
    )

    add_cpu_box(
    fig, x, 0, 0.38,
    2.7, 2.2, 0.25, "#E0DAD2", "Silicon Die"
)

    cores = [
    (-0.7, 0.55, "CORE 1", "#B89A78"),
    (0.7, 0.55, "CORE 2", "#B87355"),
    (-0.7, -0.55, "CORE 3", "#C5C7CC"),
    (0.7, -0.55, "CORE 4", "#806477")
]

    for cx, cy, core_name, core_color in cores:  
       add_cpu_box(
    fig, x+cx, cy, 0.65,
    0.85, 0.7, 0.25,
    core_color, core_name
) 
fig.add_trace(
            go.Scatter3d(
                x=[x],
                y=[-2.35],
                z=[1.0],
                mode="text",
                text=[name],
                textfont=dict(
                    size=17,
                    color="#E0DAD2",
                    family="Georgia"
                ),
                showlegend=False
            )
        )

# Visible processor name labels
fig.add_trace(go.Scatter3d(
    x=[-3.7, 3.7],
    y=[0, 0],
    z=[2.2, 2.2],
    mode="text",
    text=["PROCESSOR ALPHA",],
    textfont=dict(size=16, color="#E0DAD2", family="Georgia"),
    showlegend=False,
    hoverinfo="skip"
))

fig.update_layout(
    height=560,
    paper_bgcolor="#101014",
    plot_bgcolor="#101014",
    font=dict(
    color="#E0DAD2",
    family="Georgia",
    size=13
),
    scene=dict(
        bgcolor="#101014",
        xaxis=dict(visible=False),
        yaxis=dict(visible=False),
        zaxis=dict(visible=False),
        aspectmode="data",
        camera=dict(eye=dict(x=1.6, y=1.5, z=1.4))
    ),
    margin=dict(l=0, r=0, t=20, b=0),
    showlegend=False
)

# ---------------- 3D AUTO ROTATION ----------------

rotation_frames = []

for angle in range(0, 360, 10):
    radians = math.radians(angle)

    rotation_frames.append(
        go.Frame(
            layout=dict(
                scene=dict(
                    camera=dict(
                        eye=dict(
                            x=2.0 * math.cos(radians),
                            y=2.0 * math.sin(radians),
                            z=1.3
                        )
                    )
                )
            )
        )
    )

fig.frames = rotation_frames

fig.update_layout(
    updatemenus=[
        dict(
            type="buttons",
            showactive=False,
            x=0.02,
            y=1.08,
            buttons=[
                dict(
                    label="▶ PLAY",
                    method="animate",
                    args=[
                        None,
                        dict(
                        frame=dict(duration=100, redraw=True),    
                            transition=dict(duration=0),
                            fromcurrent=True,
                            mode="immediate"
                        )
                    ]
                ),
                dict(
                    label="⏸ PAUSE",
                    method="animate",
                    args=[
                        [None],
                        dict(
                            frame=dict(duration=0, redraw=False),
                            mode="immediate"
                        )
                    ]
                )
            ]
        )
    ]
)

st.plotly_chart(
    fig,
    use_container_width=True,
    key="processor_3d",
    config={"displayModeBar": True, "scrollZoom": True}
)

st.caption(
    "Illustrative four-core processor architecture. "
    "Conceptual visualization, not a physical CPU replica."
)

st.divider()

# ---------------- SIDEBAR ----------------

st.sidebar.title("SIMULATION CONTROL")

workload_name = st.sidebar.selectbox(
    "Select Benchmark Workload",
    list(workloads.keys())
)

st.sidebar.markdown("---")
st.sidebar.subheader("Processor Configuration")

for name, specs in processors.items():
    st.sidebar.markdown(f"**{name}**")
    st.sidebar.write(f"Clock: {specs['clock_speed']} GHz")
    st.sidebar.write(f"CPI: {specs['cpi']}")
    
# ---------------- CALCULATIONS ----------------

results, faster_processor = compare_processors(workload_name)

alpha_time = results["Processor Alpha"]
beta_time = results["Processor Beta"]

instruction_count = workloads[workload_name]

# ---------------- KPI METRICS ----------------

st.subheader("Performance Overview")

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.markdown('<div class="small-label">INSTRUCTION COUNT</div>', unsafe_allow_html=True)
    st.metric(
        label="Total Instructions",
        value=f"{instruction_count:,}"
    )

with c2:
    st.markdown('<div class="small-label">PROCESSOR ALPHA</div>', unsafe_allow_html=True)
    st.metric(
        label="Execution Time",
        value=f"{alpha_time:.8f} s"
    )

with c3:
    st.markdown('<div class="small-label">PROCESSOR BETA</div>', unsafe_allow_html=True)
    st.metric(
        label="Execution Time",
        value=f"{beta_time:.8f} s"
    )

with c4:
    st.markdown('<div class="small-label">BEST PERFORMER</div>', unsafe_allow_html=True)
    st.metric(
        label="Fastest Processor",
        value=faster_processor.replace("Processor ", "")
    )

st.divider()
# ---------------- PERFORMANCE CHART ----------------

st.subheader("Execution Time Analysis")

chart = go.Figure()

chart.add_trace(go.Bar(
    x=["Processor Alpha", "Processor Beta"],
    y=[alpha_time, beta_time],
    marker_color=["#B89A78", "#B77B82"],
    marker_line_color=["#E0DAD2", "#E0DAD2"],
    marker_line_width=1,
    text=[
        f"{alpha_time:.8f} s",
        f"{beta_time:.8f} s"
    ],
    textposition="outside",
    textfont=dict(
        color="#E0DAD2",
        size=13
    )
))

chart.update_layout(
    height=400,
    paper_bgcolor="#101014",
    plot_bgcolor="#1B1A20",
    font=dict(
        color="#E0DAD2",
        family="Georgia",
        size=13
    ),
    yaxis_title="Execution Time (seconds)",
    xaxis_title="Processor",
    margin=dict(l=30, r=30, t=40, b=30),
    showlegend=False
)

chart.update_xaxes(
    showgrid=False,
    color="#B89A78"
)

chart.update_yaxes(
    gridcolor="#51433D",
    zerolinecolor="#51433D",
    color="#B89A78"
)

st.plotly_chart(
    chart,
    use_container_width=True,
    key="execution_time_chart"
)
# ---------------- PIPELINE ----------------

st.subheader("Instruction Execution Pipeline")

pipeline = [
    ("INPUT", "#B89A78"),
    ("FETCH", "#B77B82"),
    ("DECODE", "#B87355"),
    ("EXECUTE", "#C5C7CC"),
    ("WRITE BACK", "#A99ABF")
]

cols = st.columns(5)

for col, (stage, color) in zip(cols, pipeline):
    col.markdown(
        f"""
        <div style="
            background: linear-gradient(145deg, #29282D, #1B1A20);
            border: 1px solid {color};
            border-radius: 12px;
            padding: 18px 5px;
            text-align: center;
            color: {color};
            font-family: Georgia;
            font-weight: bold;
            letter-spacing: 1px;
            box-shadow: 0 3px 12px rgba(0,0,0,0.25);
        ">
            {stage}
        </div>
        """,
        unsafe_allow_html=True
    )

st.divider()
# ---------------- FINAL RESULT ----------------

st.subheader("Benchmark Interpretation")


st.markdown("### Interactive Execution Time Calculator")

calc_col1, calc_col2 = st.columns(2)

with calc_col1:
    calc_processor = st.selectbox(
        "Select Processor",
        ["Processor Alpha", "Processor Beta"]
    )

    calc_instructions = st.number_input(
        "Instruction Count",
        min_value=1,
        value=int(instruction_count),
        step=100000
    )

with calc_col2:
    if calc_processor == "Processor Alpha":
        default_cpi = 2.0
        default_clock = 3.2
    else:
        default_cpi = 1.5
        default_clock = 2.8

    calc_cpi = st.number_input(
        "CPI",
        min_value=0.1,
        value=default_cpi,
        step=0.1
    )

    calc_clock = st.number_input(
        "Clock Rate (GHz)",
        min_value=0.1,
        value=default_clock,
        step=0.1
    )

calc_time = (
    calc_instructions * calc_cpi
) / (
    calc_clock * 1_000_000_000
)

st.metric(
    "Calculated Execution Time",
    f"{calc_time:.8f} seconds"
)

st.latex(
    r"Execution\ Time = \frac{Instruction\ Count \times CPI}{Clock\ Rate}"
)
st.divider()

st.markdown("### Performance Interpretation")

st.markdown(
    f"""
    <div style="
        background: linear-gradient(145deg, #29282D, #1B1A20);
        border: 1px solid #B89A78;
        border-left: 5px solid #B89A78;
        border-radius: 12px;
        padding: 20px;
        color: #E0DAD2;
        font-family: Georgia;
    ">
        <div style="color:#B89A78; font-size:13px;
        letter-spacing:2px;">CALCULATION RESULT</div>

        <h3 style="color:#E0DAD2;">{calc_processor}</h3>

        <p>
            Calculated execution time:
            <b>{calc_time:.8f} seconds</b>
        </p>

        <p>
            A lower execution time indicates faster completion
            of the selected workload, based on the entered
            instruction count, CPI and clock rate.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

st.divider()

st.markdown(
    """
    <div style="
        background: #1B1A20;
        border: 1px solid #B77B82;
        border-radius: 10px;
        padding: 16px;
        color: #E0DAD2;
        text-align: center;
        font-family: Georgia;
    ">
        <div style="color: #B77B82; font-size: 12px;
        letter-spacing: 2px; margin-bottom: 8px;">
            EXECUTION TIME FORMULA
        </div>
        <div style="font-size: 17px;">
            (Instruction Count × CPI) / Clock Rate
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <div style="
        text-align: center;
        color: #B89A78;
        font-family: Georgia;
        font-size: 12px;
        letter-spacing: 2px;
        padding: 22px 0 8px 0;
    ">
        NEUROCORE 3D | ACADEMIC COMPUTER ARCHITECTURE SIMULATION
    </div>
    """,
    unsafe_allow_html=True
)