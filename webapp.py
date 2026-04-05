import streamlit as st # type: ignore
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="Battery Drain Predictor", layout="centered")

# ── Title ──────────────────────────────────────────────
st.title("🔋 Battery Drain Predictor")
st.markdown("**Project 24 — Numerical Methods (23SMH-341)**")
st.markdown("Predict how long your phone lasts using **Euler** and **RK4** methods.")
st.divider()

# ── Inputs ─────────────────────────────────────────────
st.subheader("⚙️ Set Your Battery Parameters")

V0 = st.slider("Initial Charge (Full = 4.2V)", 3.1, 4.2, 4.2, step=0.1,
               help="4.2V = 100% charged, 3.0V = dead")

mode = st.selectbox("Usage Mode", ["Standby 💤", "Normal 📱", "Gaming 🎮"])
if mode == "Standby 💤":
    k = 0.08
    mode_info = "Light usage — emails, music"
elif mode == "Normal 📱":
    k = 0.15
    mode_info = "Browsing, calls, social media"
else:
    k = 0.30
    mode_info = "Heavy load — PUBG, video streaming"

st.caption(f"📌 Mode: {mode_info}  |  Drain rate k = {k}")

h = st.slider("Step Size (lower = more accurate)", 0.05, 1.0, 0.1, step=0.05,
              help="Smaller step = more accurate but slower calculation")

st.divider()

# ── Computation ────────────────────────────────────────
V_DEAD = 3.0
t_max  = 24
t      = np.arange(0, t_max + h, h)

# Exact solution
V_exact = V0 * np.exp(-k * t)

# Euler method
V_euler = [V0]
for i in range(1, len(t)):
    V_euler.append(V_euler[-1] + h * (-k * V_euler[-1]))
V_euler = np.array(V_euler)

# RK4 method
V_rk4 = [V0]
for i in range(1, len(t)):
    v  = V_rk4[-1]
    k1 = -k * v
    k2 = -k * (v + h * k1 / 2)
    k3 = -k * (v + h * k2 / 2)
    k4 = -k * (v + h * k3)
    V_rk4.append(v + (h / 6) * (k1 + 2*k2 + 2*k3 + k4))
V_rk4 = np.array(V_rk4)

# Convert voltage → battery % and CLAMP between 0 and 100
def to_percent(v):
    raw = ((v - V_DEAD) / (4.2 - V_DEAD)) * 100
    return np.clip(raw, 0, 100)   # ← THIS fixes the negative % bug

pct_exact = to_percent(V_exact)
pct_euler = to_percent(V_euler)
pct_rk4   = to_percent(V_rk4)

# Find when battery dies (RK4)
dead_time = None
for i, v in enumerate(V_rk4):
    if v <= V_DEAD:
        dead_time = round(t[i], 2)
        break

# Exact dead time (math formula)
exact_dead = round(-np.log(V_DEAD / V0) / k, 2) if V0 > V_DEAD else 0

# ── Result Cards ───────────────────────────────────────
st.subheader("📊 Prediction Result")

col1, col2, col3 = st.columns(3)
col1.metric("⏱ Exact Answer",    f"{exact_dead} hrs")
col2.metric("📐 RK4 Prediction",  f"{dead_time} hrs"  if dead_time else "> 24 hrs")
col3.metric("📉 Euler Error",
            f"{abs(round(exact_dead - dead_time, 2))} hrs" if dead_time else "—")

st.divider()

# ── Plot ───────────────────────────────────────────────
st.subheader("📈 Battery Drain Graph")

fig, ax = plt.subplots(figsize=(9, 4))
fig.patch.set_facecolor('#0f1117')
ax.set_facecolor('#1a1d27')

ax.plot(t, pct_exact, color='#2ecc71', linewidth=2.5, label='Exact Answer')
ax.plot(t, pct_euler, color='#e74c3c', linewidth=2,
        linestyle='--', label='Euler Method')
ax.plot(t, pct_rk4,   color='#3498db', linewidth=2,
        linestyle='-',  label='RK4 Method')

# Dead line
ax.axhline(y=0, color='white', linewidth=1, linestyle=':')

# Mark dead time
if dead_time and dead_time <= t_max:
    ax.axvline(x=dead_time, color='#f39c12', linewidth=1.5, linestyle='--')
    ax.text(dead_time + 0.2, 10, f'Dies @ {dead_time}h',
            color='#f39c12', fontsize=9, fontweight='bold')

# Shade dead zone
ax.fill_between(t, -5, 0, alpha=0.15, color='red')
ax.text(0.5, -4, '☠ Dead Zone (below 3.0V)', color='#e74c3c', fontsize=8)

ax.set_xlabel("Time (hours)", color='white', fontsize=11)
ax.set_ylabel("Battery %",    color='white', fontsize=11)
ax.set_title("Battery Drain Simulation", color='white', fontsize=12, fontweight='bold')
ax.set_ylim(-8, 110)
ax.set_xlim(0, t_max)
ax.tick_params(colors='#aaaaaa')
for spine in ax.spines.values():
    spine.set_edgecolor('#333344')
ax.legend(facecolor='#252830', edgecolor='#333344',
          labelcolor='white', fontsize=9)
ax.grid(True, color='#252830', linewidth=0.7)

st.pyplot(fig)

# ── Error Analysis ─────────────────────────────────────
st.divider()
st.subheader("🔬 Error Analysis")

euler_max_err = np.max(np.abs(V_euler - V_exact))
rk4_max_err   = np.max(np.abs(V_rk4   - V_exact))
ratio = euler_max_err / max(rk4_max_err, 1e-12)

col4, col5 = st.columns(2)
col4.metric("Euler Max Error", f"{euler_max_err:.5f} V",
            delta="Less accurate", delta_color="inverse")
col5.metric("RK4 Max Error",   f"{rk4_max_err:.7f} V",
            delta="More accurate", delta_color="normal")

st.info(f"💡 RK4 is **{ratio:.0f}x more accurate** than Euler for step size h = {h}. "
        f"RK4 samples the slope 4 times per step instead of 1, giving much better results.")

# ── How it works ───────────────────────────────────────
st.divider()
with st.expander("📚 How does this work? (click to read)"):
    st.markdown("""
**The ODE (Ordinary Differential Equation):**
```
dV/dt = -k × V(t)
```
This means: voltage drops at a rate proportional to current voltage.

**Exact Solution:**
```
V(t) = V₀ × e^(-k×t)
```

**Euler Method** (simple, one slope per step):
```
V_next = V + h × (-k × V)
```

**RK4 Method** (4 slopes per step, weighted average):
```
k1 = -k × V
k2 = -k × (V + h×k1/2)
k3 = -k × (V + h×k2/2)
k4 = -k × (V + h×k3)
V_next = V + (h/6) × (k1 + 2k2 + 2k3 + k4)
```
RK4 is much more accurate because it looks ahead before taking each step.
    """)