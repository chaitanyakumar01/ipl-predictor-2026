# 🏏 IPL Match Predictor 2026 🔮

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-Framework-black?logo=flask)
![Scikit-Learn](https://img.shields.io/badge/Machine%20Learning-Scikit--Learn-orange)
![TailwindCSS](https://img.shields.io/badge/Tailwind_CSS-38B2AC?logo=tailwind-css&logoColor=white)
![Deployed on Render](https://img.shields.io/badge/Deployed-Render-46E3B7?logo=render&logoColor=white)

A full-stack, machine learning-powered web application that predicts the win probability of IPL matches. Moving beyond simple historical data, this engine uses a custom **Weighted Impact Score** and **Active Squad Logic** to deliver highly realistic predictions with dynamic AI-generated insights.

**🔗 Live Demo:** [IPL Predictor 2026 on Render](https://ipl-predictor-2026.onrender.com)

---

## ✨ Key Features

* **🧠 AI Insight Engine:** Doesn't just give you a percentage; it generates context-aware text explaining *why* a team is favored (e.g., highlighting superior bowling form or batting momentum).
* **⚖️ Weighted Impact Scoring:** Solves the "runs vs. wickets" scaling issue. Normalizes data by equating 1 Wicket to 20 Runs, preventing extreme outlier predictions (like 94%-6%) and ensuring realistic match-ups.
* **🔄 Active Squad Mapping:** Dynamically pulls data based on the updated 2026 IPL squads. Traded/released players (like KL Rahul to DC) reflect accurate stats for their current teams.
* **⚡ Premium UI/UX:** Features a modern "Glassmorphism" design built with Tailwind CSS, complete with smooth requestAnimationFrame number counters and glowing 3D hover effects.
* **📱 Fully Responsive:** Seamless experience across desktop, tablet, and mobile browsers.

## 🛠️ Tech Stack

* **Frontend:** HTML5, Tailwind CSS, Vanilla JavaScript (Animations & Fetch API)
* **Backend:** Python, Flask
* **Machine Learning:** Scikit-Learn (Random Forest Classifier), Pandas, NumPy
* **Deployment:** Render, Gunicorn

## 🚀 How It Works Under the Hood

The prediction model takes into account:
1.  **Recent Team Form:** Runs scored and wickets taken in the last 5 matches.
2.  **Toss Impact:** Adjusts win probability subtly based on toss decisions.
3.  **Data Smoothing:** Caps extreme probabilities between 10% and 90% to maintain real-world cricket unpredictability.

---

