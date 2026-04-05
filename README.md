# 🔋 Battery Drain Predictor 🔋

a simply implementation to find how long your phone will last with how much battery it has using python and mathematics 

---

## 🌐 Live Demo

👉 **[Open Live App](https://battery-drain-predictor-kbhmmt6jlhgnehf9qnw6i8.streamlit.app/)**

---

## What does this app do?

A phone starts at 4.2V (100% charged) and dies at 3.0V (0%).
This app predicts **exactly when your phone battery will die** using numerical methods to solve an ODE (Ordinary Differential Equation).

---

## the working behind the seens 

The battery discharge follows this ODE:

```
dV/dt = -k × V(t)
```

Exact solution:
```
V(t) = V₀ × e^(-k×t)
```

We solve this numerically using two methods and compare their accuracy:

| Method | How it works | Accuracy |
|--------|-------------|----------|
| **Euler** | One slope per step | Less accurate |
| **RK4** | Four slopes per step (weighted average) | Much more accurate |

---

## Features

- Set initial battery voltage (3.1V – 4.2V)
- Choose usage mode: Standby, Normal, Gaming
- Control step size to see how accuracy changes
- Live graph showing Exact vs Euler vs RK4
- Error analysis comparing both methods
- Predicts exact hour when battery dies

---

## Run Locally

```bash
git clone https://github.com/parisharma-10/battery-drain-predictor
cd battery-drain-predictor
pip install -r requirements.txt
streamlit run webapp.py
```

---

## Tech Stack

- Python 3
- Streamlit
- NumPy
- Matplotlib / Plotly

---

## Author

**Pari Sharma**
