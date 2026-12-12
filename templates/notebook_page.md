---
notebook: 1                              # number in notebooks_phase_2/, from 01
title: Short title
date: 2026-12-14                         # day the notebook was run
arc: theme                               # free text, e.g. audio, composition
ipynb: notebooks_phase_2/01_short_name.ipynb
findings: [1, 2]                         # first and last P2-F number on this page; [] if none
predictions: {made: 3, confirmed: 2}
status: in-progress                      # in-progress | complete | abandoned
---

# nb01 — Short title

## Question

One or two sentences: what this notebook tests and why now.

## Predictions (written before running)

1. …
2. …
3. …

## Method

Data, windows, features, and anything that differs from earlier notebooks.

## Results

| Dataset | Class | d_nearest |
|---|---|---|
| … | … | … |

![What the figure shows](../assets/nb01/figure.png)

## Findings

### P2-F1 — One-line claim — confirmed

**Prediction:** … **Evidence:** … **What it means:** …

### P2-F2 — One-line claim — refuted

**Prediction:** … **Evidence:** … **What it means:** …

## What it changes

How this moves the overall picture, in a few sentences.

## Next question

The question this points to. Copy it into docs/phase_2/next.md.
