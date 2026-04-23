"""
============================================================================
SIMULASI MONTE CARLO — PEMBAGIAN LEMBAR JAWABAN UJIAN
MODUL PRAKTIKUM 6 | VERIFICATION & VALIDATION (MODSIM)
============================================================================
"""

import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go

st.set_page_config(page_title="Monte Carlo MODSIM", layout="wide")

st.title("🎯 Monte Carlo Simulation — Pembagian Lembar Jawaban")

# =========================
# INPUT
# =========================
col1, col2, col3 = st.columns(3)

with col1:
    N = st.number_input("Jumlah Mahasiswa", min_value=1, value=30)

with col2:
    runs = st.number_input("Jumlah Simulasi (Monte Carlo)", min_value=1, value=500)

with col3:
    seed = st.number_input("Random Seed", min_value=0, value=42)

np.random.seed(seed)

# =========================
# FUNGSI SIMULASI
# =========================
def simulate_once(N):
    service_times = np.random.uniform(1, 3, N)
    
    current_time = 0
    wait_times = []
    
    for t in service_times:
        wait_times.append(current_time)
        current_time += t
    
    total_time = current_time
    avg_wait = np.mean(wait_times)
    
    return total_time, avg_wait

# =========================
# MONTE CARLO
# =========================
total_times = []
avg_waits = []

for _ in range(runs):
    total, avg = simulate_once(N)
    total_times.append(total)
    avg_waits.append(avg)

total_times = np.array(total_times)
avg_waits = np.array(avg_waits)

# =========================
# STATISTIK
# =========================
st.subheader("📊 Hasil Monte Carlo")

col1, col2, col3 = st.columns(3)

col1.metric("Rata-rata Total Waktu", f"{np.mean(total_times):.2f}")
col2.metric("Minimum Total Waktu", f"{np.min(total_times):.2f}")
col3.metric("Maximum Total Waktu", f"{np.max(total_times):.2f}")

col4, col5 = st.columns(2)

col4.metric("Rata-rata Waktu Tunggu", f"{np.mean(avg_waits):.2f}")
col5.metric("Std Dev Total Waktu", f"{np.std(total_times):.2f}")

# =========================
# HISTOGRAM TOTAL TIME
# =========================
st.subheader("📈 Distribusi Total Waktu")

fig1 = go.Figure()
fig1.add_trace(go.Histogram(x=total_times))

fig1.update_layout(
    title="Distribusi Total Waktu (Monte Carlo)",
    xaxis_title="Total Waktu",
    yaxis_title="Frekuensi"
)

st.plotly_chart(fig1, use_container_width=True)

# =========================
# HISTOGRAM WAIT TIME
# =========================
st.subheader("📈 Distribusi Rata-rata Waktu Tunggu")

fig2 = go.Figure()
fig2.add_trace(go.Histogram(x=avg_waits))

fig2.update_layout(
    title="Distribusi Rata-rata Waktu Tunggu",
    xaxis_title="Waktu Tunggu",
    yaxis_title="Frekuensi"
)

st.plotly_chart(fig2, use_container_width=True)

# =========================
# BOXPLOT
# =========================
st.subheader("📦 Boxplot Analisis")

fig3 = go.Figure()
fig3.add_trace(go.Box(y=total_times, name="Total Waktu"))
fig3.add_trace(go.Box(y=avg_waits, name="Waktu Tunggu"))

st.plotly_chart(fig3, use_container_width=True)

# =========================
# INTERPRETASI
# =========================
st.subheader("🧠 Interpretasi")

st.write(f"""
- Dari {runs} simulasi:
- Rata-rata total waktu ≈ **{np.mean(total_times):.2f} menit**
- Rentang waktu: **{np.min(total_times):.2f} – {np.max(total_times):.2f} menit**
- Variasi menunjukkan adanya ketidakpastian waktu pelayanan
- Semakin banyak simulasi → hasil semakin stabil
""")