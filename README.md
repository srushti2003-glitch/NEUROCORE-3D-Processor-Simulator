# NEUROCORE 3D
### Computer Architecture Performance Intelligence Simulator

## Project Overview
NEUROCORE 3D is a Python-based interactive simulator designed to compare the performance of two processors using fundamental computer architecture parameters.

The simulator calculates processor execution time based on instruction count, cycles per instruction (CPI), and clock rate. It presents the comparison through interactive visualizations, a 3D processor architecture model, and benchmark analysis.

## Project Objective
To understand and compare processor performance by calculating execution time across different workloads and identifying the processor with better execution performance.

## Execution Time Formula

**Execution Time = (Instruction Count × CPI) / Clock Rate**

## Key Features
- Interactive 3D processor architecture visualization.
- Comparison of two processors: Processor Alpha and Processor Beta.
- Execution time calculation using CPU performance parameters.
- Multiple workload-based benchmark analysis.
- Interactive performance charts.
- Instruction execution pipeline visualization.
- Automatic identification of the faster processor.
- Benchmark interpretation and performance overview.

## Technologies Used
- Python
- Streamlit
- Plotly
- NumPy
- Pandas
- Matplotlib
- VPython

## Project Structure
- `app.py` – Main interactive simulator application.
- `benchmark_data.py` – Benchmark data and performance calculations.
- `main.py` – Main Python program.
- `processor_3d.py` – Separate 3D processor visualization script.
- `performance_chart.png` – Performance chart.
- `requirements.txt` – Required Python libraries.

## How to Run the Project

1. Install Python.
2. Clone or download this repository.
3. Open the project folder in the terminal.
4. Install the required libraries:

```bash
pip install -r requirements.txt
```

5. Run the application:

```bash
streamlit run app.py
```

6. Open the local URL displayed in the terminal.

## Learning Outcomes
- Understanding CPU performance parameters.
- Applying the execution time formula.
- Comparing processor performance.
- Understanding instruction execution stages.
- Using Python for computer architecture simulation and visualization.

## Author
**Srushti B Surapur**  
MSc Digital Forensics and Information Security  
Jain (Deemed-to-be University), School of Science

## Repository
[NEUROCORE 3D – GitHub Repository](https://github.com/srushti2003-glitch/NEUROCORE-3D-Processor-Simulator)
