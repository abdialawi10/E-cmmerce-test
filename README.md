# E-commerce Funnel & A/B Test Analysis

A conversion analytics project that evaluates an e-commerce funnel and measures whether a redesigned landing page improves purchase conversion.

## Business Question

Did the new landing page improve conversion, where are users dropping out of the funnel, and does performance vary by device or acquisition source?

## Skills Demonstrated

- Funnel analysis
- A/B testing
- Conversion rate optimization (CRO)
- SQL CASE statements and grouped analysis
- Python statistical testing
- Revenue-per-session analysis

## Experiment Result

In the synthetic experiment, the New Landing Page produced a **30.3% relative lift** in purchase conversion versus Control. The included Python script performs a two-proportion z-test to assess statistical significance.

## Business Interpretation

A good analyst should not stop at 'Variant B won.' This project also checks funnel stages and device/source performance to identify where the redesign helped and whether the effect is consistent enough to support rollout.

## How to Run

```bash
pip install pandas
cd python
python ab_test.py
```
