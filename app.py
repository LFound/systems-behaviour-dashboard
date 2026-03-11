import os
from pathlib import Path

import pandas as pd
import streamlit as st

BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"

st.set_page_config(page_title="Systems Behaviour Dashboard", layout="wide")

st.title("Systems Behaviour Dashboard")
st.markdown(
    """
A unified workbench for exploring a systems engineering portfolio focused on:

- load and queue dynamics
- backpressure and overload protection
- retry amplification and cascading failure
- control loops and stability
- concurrent worker systems
- implementation cost and performance
"""
)

project = st.sidebar.selectbox(
    "Select Project",
    [
        "Overview",
        "Systems Load Simulator",
        "Load Backpressure Service",
        "Retry Storm Simulator",
        "Control Loop Stability Simulator",
        "Concurrent Worker Queue",
        "C++ Task Processing Engine",
    ],
)

def show_images(folder_name, expected_images):
    folder = DATA_DIR / folder_name
    cols = st.columns(2)

    shown = 0
    for image_name in expected_images:
        image_path = folder / image_name
        if image_path.exists():
            cols[shown % 2].image(str(image_path), caption=image_name.replace("_", " "))
            shown += 1

    if shown == 0:
        st.info("No images found for this project yet.")

def show_csv_preview(folder_name, csv_name):
    csv_path = DATA_DIR / folder_name / csv_name
    if csv_path.exists():
        st.subheader("Sample Results")
        df = pd.read_csv(csv_path)
        st.dataframe(df, use_container_width=True)
    else:
        st.info(f"No CSV found: {csv_name}")

if project == "Overview":
    st.header("Portfolio Overview")
    st.markdown(
        """
This dashboard brings together six systems-focused projects:

1. **Systems Load Simulator**  
   Models queueing, latency, throughput, and scheduling tradeoffs.

2. **Load Backpressure Service**  
   Demonstrates bounded queues, worker pools, and overload rejection.

3. **Retry Storm Simulator**  
   Explores retry amplification, permanent failures, and resilience limits.

4. **Control Loop Stability Simulator**  
   Compares no-control, aggressive, and damped feedback strategies.

5. **Concurrent Worker Queue (Go)**  
   Shows bounded concurrent processing and load-dependent acceptance behaviour.

6. **C++ Task Processing Engine**  
   Measures the computational cost of implementation choices in task pipelines.

The goal is to make the behaviour of burst-sensitive systems easier to observe and compare.
"""
    )

elif project == "Systems Load Simulator":
    st.header("Systems Load Simulator")
    st.markdown(
        """
This project studies queue depth, latency, throughput, and scheduling behaviour
under changing load and worker capacity.
"""
    )
    show_csv_preview("systems-load-simulator", "results_summary.csv")
    show_images(
        "systems-load-simulator",
        [
            "average_latency.png",
            "throughput.png",
            "queue_comparison.png",
            "policy_avg_latency.png",
            "policy_max_latency.png",
        ],
    )

elif project == "Load Backpressure Service":
    st.header("Load Backpressure Service")
    st.markdown(
        """
This service demonstrates bounded queue behaviour, backpressure, and overload rejection
under increasing request pressure.
"""
    )
    show_csv_preview("load-backpressure-service", "load_experiment_results.csv")
    show_images(
        "load-backpressure-service",
        [
            "acceptance_rate_vs_delay.png",
            "rejected_requests_vs_delay.png",
        ],
    )

elif project == "Retry Storm Simulator":
    st.header("Retry Storm Simulator")
    st.markdown(
        """
This simulator explores how retries amplify work under failure pressure,
and how permanent failures rise as recovery limits are reached.
"""
    )
    show_csv_preview("retry-storm-simulator", "retry_storm_results.csv")
    show_images(
        "retry-storm-simulator",
        [
            "total_attempts_vs_failure_rate.png",
            "permanent_failures_vs_failure_rate.png",
        ],
    )

elif project == "Control Loop Stability Simulator":
    st.header("Control Loop Stability Simulator")
    st.markdown(
        """
This simulator compares fixed, aggressive, and damped control strategies
to study backlog growth, oscillation, and regulation tradeoffs.
"""
    )
    show_images(
        "control-loop-stability-simulator",
        [
            "queue_depth_by_mode.png",
            "worker_count_by_mode.png",
        ],
    )

elif project == "Concurrent Worker Queue":
    st.header("Concurrent Worker Queue (Go)")
    st.markdown(
        """
This Go project demonstrates a bounded concurrent worker system with
goroutines, channels, and load-dependent acceptance/rejection behaviour.
"""
    )
    show_csv_preview("concurrent-worker-queue", "experiment_results.csv")
    show_images(
        "concurrent-worker-queue",
        [
            "accepted_vs_delay.png",
            "rejected_vs_delay.png",
        ],
    )

elif project == "C++ Task Processing Engine":
    st.header("C++ Task Processing Engine")
    st.markdown(
        """
This C++ benchmark compares naive and optimized task-processing pipelines
to show how allocation strategy and memory layout affect computational cost.
"""
    )
    show_csv_preview("cpp-task-processing-engine", "benchmark_results.csv")
    show_images(
        "cpp-task-processing-engine",
        [
            "processing_time_comparison.png",
            "speedup_by_task_count.png",
        ],
    )