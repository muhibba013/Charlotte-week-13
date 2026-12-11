# Week 13 Class 5 – Automated Well-Health Dashboard Findings

## 1. Observation: Oil Production Rate

WELL-NORTH recorded a higher average oil production rate of **635.15 barrels per day (bpd)** compared with WELL-SOUTH, which recorded an average of **503.32 bpd** during the 42-day observation period.

WELL-NORTH production ranged from 502.0 to 798.8 bpd, while WELL-SOUTH ranged from 324.3 to 605.4 bpd.

## 2. Observation: Pressure and Downtime

WELL-NORTH recorded an average pressure of **3,130.67 psi**, based on 40 valid readings, compared with **2,732.58 psi** for WELL-SOUTH, based on 41 valid readings.

The downtime chart shows that WELL-NORTH accumulated **50.8 hours** of simulated downtime, while WELL-SOUTH accumulated **48.0 hours**.

The correlation heatmap also shows a strong positive correlation between pressure and oil production rate (r = 0.871), and a moderate negative correlation between oil production rate and downtime (r = -0.438). These relationships do not establish causation.

## 3. Limitation

This analysis uses synthetic training data covering only two fictional wells over 42 days. Three pressure readings are missing and were preserved as missing rather than replaced with estimated values. The limited and simulated dataset may not represent actual field operating conditions.

Furthermore, correlation does not establish causation, and the simulated downtime values should not automatically be interpreted as confirmed non-productive time (NPT).