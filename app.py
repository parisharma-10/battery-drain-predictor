# ============================================
#   BATTERY DRAIN PREDICTOR
#   Project 24 - Numerical Methods
# ============================================
#   QUESTION: A phone starts at 4.2V (100%).
#   When will it die (reach 3.0V)?
#   We solve this using Euler and RK4 methods.
# ============================================

import numpy as np
import matplotlib.pyplot as plt

# ── STEP 1: Set battery details ──────────────
start_voltage  = 4.2   # Phone fully charged (Volts)
dead_voltage   = 3.0   # Phone dies below this (Volts)
k              = 0.15  # How fast battery drains (higher = drains faster)
step_size      = 0.5   # Check every 0.5 hours
total_hours    = 14    # Simulate for 14 hours

print("=" * 50)
print("       BATTERY DRAIN PREDICTOR")
print("=" * 50)
print(f"  Start Voltage : {start_voltage}V (100% charged)")
print(f"  Dead Voltage  : {dead_voltage}V (0% / phone off)")
print(f"  Drain Rate (k): {k}")
print("=" * 50)

# ── STEP 2: Euler Method ─────────────────────
# Simple method: take one step at a time
# Formula: V_next = V_current + step * (-k * V_current)

print("\n--- EULER METHOD ---")
print(f"{'Hour':>6}  {'Voltage':>10}  {'Battery %':>10}  {'Status':>10}")
print("-" * 45)

euler_times    = []
euler_voltages = []

V = start_voltage   # start from full charge
t = 0               # start from hour 0
euler_dead_time = None

while t <= total_hours:
    # Save current values
    euler_times.append(t)
    euler_voltages.append(V)

    # Calculate battery percentage
    percent = ((V - dead_voltage) / (start_voltage - dead_voltage)) * 100
    percent = max(0, min(100, percent))  # keep between 0-100

    # Status
    if V >= 4.0:
        status = "Full"
    elif V >= 3.5:
        status = "Good"
    elif V >= 3.2:
        status = "Low"
    else:
        status = "DEAD"

    print(f"{t:>6.1f}  {V:>10.4f}  {percent:>9.1f}%  {status:>10}")

    # Check if battery died
    if V <= dead_voltage and euler_dead_time is None:
        euler_dead_time = t

    # EULER FORMULA: calculate next voltage
    V = V + step_size * (-k * V)
    t = t + step_size

# ── STEP 3: RK4 Method ───────────────────────
# Better method: takes 4 slope samples per step
# Much more accurate than Euler

print("\n--- RK4 METHOD ---")
print(f"{'Hour':>6}  {'Voltage':>10}  {'Battery %':>10}  {'Status':>10}")
print("-" * 45)

rk4_times    = []
rk4_voltages = []

V = start_voltage
t = 0
rk4_dead_time = None

while t <= total_hours:
    rk4_times.append(t)
    rk4_voltages.append(V)

    percent = ((V - dead_voltage) / (start_voltage - dead_voltage)) * 100
    percent = max(0, min(100, percent))

    if V >= 4.0:
        status = "Full"
    elif V >= 3.5:
        status = "Good"
    elif V >= 3.2:
        status = "Low"
    else:
        status = "DEAD"

    print(f"{t:>6.1f}  {V:>10.4f}  {percent:>9.1f}%  {status:>10}")

    if V <= dead_voltage and rk4_dead_time is None:
        rk4_dead_time = t

    # RK4 FORMULA: 4 slope samples
    slope1 = -k * V
    slope2 = -k * (V + 0.5 * step_size * slope1)
    slope3 = -k * (V + 0.5 * step_size * slope2)
    slope4 = -k * (V + step_size * slope3)
    average_slope = (slope1 + 2*slope2 + 2*slope3 + slope4) / 6

    V = V + step_size * average_slope
    t = t + step_size

# ── STEP 4: Exact Answer (pure math formula) ─
exact_dead_time = -np.log(dead_voltage / start_voltage) / k

# ── STEP 5: Final Result ─────────────────────
print("\n" + "=" * 50)
print("         FINAL PREDICTION RESULT")
print("=" * 50)
print(f"  Exact Answer  : Phone dies at {exact_dead_time:.2f} hours")
print(f"  Euler Predicts: Phone dies at {euler_dead_time} hours")
print(f"  RK4 Predicts  : Phone dies at {rk4_dead_time} hours")
print("=" * 50)
print(f"\n  Your phone will last approx {exact_dead_time:.1f} hours")
print(f"  That is about {exact_dead_time/24*100:.0f}% of a full day\n")

# ── STEP 6: Plot the Graph ───────────────────
t_exact = np.linspace(0, total_hours, 300)
V_exact = start_voltage * np.exp(-k * t_exact)

plt.figure(figsize=(10, 6))
plt.title("Battery Drain Prediction — How long will your phone last?",
          fontsize=13, fontweight='bold')

plt.plot(t_exact, V_exact,
         color='green', linewidth=2.5, label='Exact Answer')
plt.plot(euler_times, euler_voltages,
         color='red', linewidth=2, linestyle='--',
         marker='o', markersize=5, label='Euler Method')
plt.plot(rk4_times, rk4_voltages,
         color='blue', linewidth=2,
         marker='s', markersize=4, label='RK4 Method')

# Mark the dead zone
plt.axhline(y=dead_voltage, color='black', linestyle=':',
            linewidth=1.5, label='Phone Dies (3.0V)')
plt.fill_between(t_exact, 0, dead_voltage,
                 alpha=0.1, color='red', label='Dead Zone')

# Mark when phone dies
plt.axvline(x=exact_dead_time, color='orange',
            linestyle='--', linewidth=1.5)
plt.text(exact_dead_time + 0.1, 3.3,
         f'Dies at\n{exact_dead_time:.1f} hrs',
         color='orange', fontsize=10, fontweight='bold')

plt.xlabel("Time (Hours)", fontsize=12)
plt.ylabel("Battery Voltage (V)", fontsize=12)
plt.ylim(2.5, 4.5)
plt.xlim(0, total_hours)
plt.legend(fontsize=10)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("battery_graph.png", dpi=150)
print("  Graph saved as 'battery_graph.png'")
plt.show()