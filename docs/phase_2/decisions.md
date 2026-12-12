# Phase 2 decisions

Method choices made during Phase 2, newest first. Each entry: date, notebook, the decision, and why.

The Phase 1 decisions are in the [Phase 1 archive](../phase_1/DECISIONS.md).

## 12 December 2026 — nb02

- **The class vocabulary can be rebuilt at any resolution `n` and cycle factor `k`.** nb43/nb44's generators are rewritten with `n` points and `k` times the cycles in the four cycle classes. `n = 64, k = 1` reproduces the Phase 1 vocabulary exactly and stays the default.
- **Phase 2 notebooks use at least 64 points.** At 32 points the far field reads seasonal instead of irregular_osc (P2-F9).
- **The far-field switch point** is the shortest window from which at least half of the windows read irregular_osc at every longer window on the grid, with one exception allowed.
- **Simulations run at 3000 steps per τ** (nb01 used 1000) so that 256 block means never need more than one step per block. Block means are computed with cumulative sums.

## 12 December 2026 — nb01

- **Every window is reduced to 64 points before it is fingerprinted.** Block means are the default and 64 point samples are the check. Phase 1 fingerprinted windows at their raw length, so features such as slope and zero-crossing rate changed with window length as well as with shape. At a fixed 64 points the window length in units of τ is the only thing that changes along a scale sweep, and 64 points is the length the classifier was trained on.
- **The 8-class classifier from nb43/nb44 is the Phase 2 reference**, copied unchanged into each notebook. eco_cycle stays retired, as decided in nb40.
- **Classes are grouped into the four ODE families of the Phase 1 paper** (section 3) for family-level scoring: first-order (trend, integrated_trend, declining_monotonic), second-order (burst, oscillator, declining_osc), two-frequency (seasonal) and noise (irregular_osc).
- **A class at a given window length is the modal class of 30 windows**, reported with the share of windows in it, because short windows are unstable (P2-F4).
