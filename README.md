# 🏏 Momentum is a Myth — IPL Data Analysis

🚨 Built for ORU IPL Analytics Hackathon

---

## 💡 The Idea

In cricket, we often hear:

> *“That team has momentum.”*

But is momentum actually continuous — or is it just a few explosive moments that shape the game?

This project analyzes 18 seasons of IPL ball-by-ball data to challenge that belief.

---

## 🎯 Objective

To investigate whether matches are won through sustained dominance (momentum) or through **short bursts of high-impact events**.

---

## ⚙️ Methodology

### 1. Data Processing
- Used ball-by-ball IPL dataset (2008–2025)
- Aggregated data at the **over level**
- Extracted key features:
  - Runs
  - Wickets
  - Dot balls
  - Boundaries (4s & 6s)

---

### 2. Momentum Score

A custom **Momentum Score** was designed to quantify impact per over:

Momentum = Runs + (Wickets × 12) - (Dot Balls × 0.5) + (4s × 2) + (6s × 3)


Each over becomes a unit of **match influence**, not just raw scoring.

---

### 3. Turning Points

Momentum swings were calculated using:
Swing = Current Over Momentum − Previous Over Momentum


This helps identify:
- Match-defining overs  
- Sudden shifts in control  
- High-pressure moments  

---

## 📊 Key Insights

### 🔥 1. Matches Are Decided by a Few Overs
On average, just **2–3 overs contribute a majority of total match momentum**.

👉 IPL matches are shaped by moments, not sustained dominance.

---

### ⏱️ 2. Death Overs Dominate Impact
Overs in the **15–20 range** consistently show the highest volatility.

👉 Late-game execution matters more than early stability.

---

### ⚡ 3. Momentum Is Not Continuous
Winning teams often **lose momentum for large parts of the match**.

👉 Momentum appears in bursts, not as a steady trend.

---

### ⚔️ 4. Momentum Doesn’t Always Match Results
In several matches:
- The team with **higher total momentum still lost**

👉 This proves:

> Timing of momentum > Amount of momentum

---

## 🧠 What This Means

This analysis challenges a common narrative in cricket:

> Matches are not controlled by constant pressure —  
> they are decided by a few critical overs where everything changes.

---

## 📊 Interactive App

The Streamlit app allows you to:

- Select a **season and match**
- Visualize **momentum over time**
- Identify **turning points**
- Get **automated match insights**
- Compare **momentum vs actual winner**

---

## 🛠 Tech Stack

- Python  
- Pandas  
- Plotly  
- Streamlit  

---

## 🚀 How to Run

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Project Structure
project/
│
├── data/
│   ├── deliveries.csv
│   └── matches.csv
│
├── momentum.py
├── app.py
├── insights.py
├── README.md


## Conclusion

" IPL matches are not decided by 120 balls, they are decided by a handful of moments."

