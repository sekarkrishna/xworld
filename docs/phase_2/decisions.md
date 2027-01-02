# Phase 2 decisions

Method choices made during Phase 2, newest first. Each entry: date, notebook, the decision, and why.

The Phase 1 decisions are in the [Phase 1 archive](../phase_1/DECISIONS.md).

## 1 January 2027 — nb20

- **Lab days are used only while the mote's battery stays at or above 2.40 V** (10-minute medians, the whole day), because below it the class link between temperature and humidity falls to the noise pair's level (P2-F82). The second half of the lab record is readable on that condition.

## 21 December 2026 — nb19

- **A class-to-class map is scored against the receptor's habit** (the training half's most common second class) as well as against keeping the class and against re-paired windows, because a map can beat keeping the class just by always calling the second instrument's most common class.
- **A map is learned on one half of the units and scored on the other, then the halves swap**, so every window is called once by a map that never saw it; the split is redrawn 200 times to check it does not rest on one draw.

## 20 December 2026 — nb18

- **For Arc D, the class is what the 8-generator vocabulary reads** through nb17's reader (stretch to 64 points, 11 features, at least 64 raw points). Phase 1's labels that came from other frames (Chronos, clustering) are history, not targets. Krishna chose this over changing the vocabulary to fit Phase 1's labels.
- **Arc D verdicts are reported separately for a second instrument of the same quantity and of a different quantity**, because the two give different answers (P2-F75).

## 17 December 2026 — nb17

- **The noise test is measured against the reader's own points:** white noise, and red noise with a correlation time of half a reader point (half a block for block means, half a raw sample for stretching), must both read irregular_osc at least 90% of the time at each length read. The fixed AR(1) 0.9 test at the raw sampling is reported only where the record is long enough for that noise to be shorter than one block. Since nb03 the fixed test ran on 2000 raw points, where it was already shorter than a block (P2-F72).
- **No class is read from fewer than 64 raw points**, by any reader. Every reader tried fails the noise test below that (P2-F72), as nb02 found for simulations.

## 15 December 2026 — nb16

- **An Arc D class verdict counts only from a fixed reader** that passes the noise test at the window lengths used and reads Phase 1's anchor series as Phase 1 labelled them (COVID first waves burst, Arctic ice declining_osc, temperature irregular_osc, sea level integrated_trend, CO2's cycle seasonal). The reader is chosen on the first instrument only. nb16's verdicts, from Phase 1's stretch-to-64 reading, are provisional (P2-F69).
- **A lag search that stops at its edge is reported**, with a fixed-lag check beside it.

## 15 December 2026 — nb13

- **Lab window starts sit on a grid whose step divides one day** (144 steps), so whole-day re-pairings exist at every window length. With starts placed freely, four lengths had no usable re-pairings.
- **Buoy windows longer than about two weeks are tested on anomalies** (each calendar month's average removed), because at a month long the shared season brings back a share the event doesn't explain (P2-F61).
- **The collapse test is decided as refuted** for the event share (P2-F58): it is not repeated in later notebooks.

## 15 December 2026 — nb12

- **Receptor pairs are classed before measuring** (A same kind, B two instruments on one process, C indirect, D driven by something else), each with a share band. Ten pairs met their band at 80% (P2-F53).
- **A share counts as part of the event only if it is above the bar, above the noise floor and at least 0.10**, because a receptor with a strong regular cycle can clear the bar with a share of 0.02 (P2-F56).
- **Delays are found on the first half of the record** by cross-correlation within a fixed search range, after any sign flip set by physics.

## 13 December 2026 — nb11

- **Event share = 1 − matched / re-paired median fingerprint distance** is the measure of how much of a shape belongs to the event (P2-F49).
- **Every event-share run includes an independent noise pair** with the same window lengths and spacing. A share counts only if it is above the re-paired bar and above the largest share the noise pair reaches, because chance alone gave up to 0.10 (P2-F52).
- **The re-paired bar shifts the whole Y record by one offset**, rather than drawing a separate Y window for each X window, so that overlapping neighbouring windows stay together.

## 13 December 2026 — nb10

- **A pair is scored by the distance test only if it has at least 10 windows that do not overlap.** The monthly ice pairs had about 5 to 8 and could not be judged (P2-F48).
- **Series with a strong yearly cycle are tested on anomalies** (each calendar month's average removed), because otherwise every window is mostly the same cycle.
- **Re-pairings keep the calendar** for the distance test too: whole days for the lab, whole years for ice, at least 10 days for the buoy.

## 13 December 2026 — nb09

- **Arc B shape tests use the fingerprint distance between matched windows** (6 features, standardized with the vocabulary's scaler) against windows re-paired at other times, as the main measure. Family agreement stays as a coarse check, because with few windows it cannot separate matched from re-paired (P2-F42).
- **Shapes are compared at the physically expected delay on raw series**, not after a fitted mapping, because the mapping lifts agreement at matched and mismatched times alike (P2-F44).
- **Windows taken from one record are spaced at least 24 hours apart**, so one event does not supply many near-identical windows.

## 13 December 2026 — nb08

- **Sea state is classed by wave age**, g·T/(2π·U) above 1.2 for swell, using the buoy's own wind (about 4 m up) and dominant period.
- **A flag's mismatched-time baseline must keep the flag's overall share**, because shifting a flag into the other half changes how often it is on (P2-F36). From nb09, flags are shifted within the held-out half only.
- **Receptor pairs are also read within a sea-state regime**, because the same sensor follows different events in different regimes (P2-F37).

## 13 December 2026 — nb07

- **A receptor added to another is tested by its gain in held-out R²**, against the same gain with that receptor at mismatched times. The first receptor keeps its chosen form, delay and spread.
- **From nb08, an added receptor counts only if its gain also holds with the halves swapped**, because pressure's gain on one split reversed on the other (P2-F32).

## 13 December 2026 — nb06

- **The mapping form is chosen on the training half only**, by fitting each form on its first three quarters and scoring it on the last quarter. The baseline repeats the whole procedure, form choice included.
- **The delay of a smoothed mapping is read as d + T**, the centre of the response, not d alone, because delay and spread trade off (P2-F29).
- **From nb07, a mapping holds only if its held-out R² is above zero as well as above its baseline**, because a baseline far below zero can be beaten by a useless mapping (P2-F31).

## 13 December 2026 — nb05

- **Arc B tests a mapping between receptors, not identical shapes**, following Krishna's reframing: receptors are equivalent if a simple mapping links them reproducibly. The charter's pass mark is not changed yet.
- **Each pair is lined up at the delay physics expects**, and the delay search stays within ±3 times that delay (at least ±3 steps), never across the whole record.
- **The mapping has four parameters**: delay, exponential spread, gain (which can be negative) and offset. It is fitted on the first half of a record and tested on the second.
- **The mismatched-time baseline keeps the calendar** (whole years, whole days), because a shared calendar alone can make a mapping fit (P2-F24).
- **Receptor stability is checked before a failed mapping is counted**, because a drifting sensor breaks the mapping (P2-F23).

## 12 December 2026 — nb04

- **Arc B starts at nb04**, earlier than the charter's planned nb09, because Arc A has settled what it can with the current classifier (P2-F8, P2-F9, P2-F14, P2-F15).
- **Paired receptors are read at matched windows** (same start and length) and every pair is compared with a time-shuffled baseline, because a shared calendar alone can give high agreement (P2-F19).
- **Pairs whose receptors move in opposite directions are also scored with one sign flipped** (P2-F20).
- **A window is used only if at least 95% of its points were recorded in both series**; shorter gaps are filled by linear interpolation.
- **Pairs come from the data cache only for now.** The download hosts for the planned pairs (F10.7 flux, SOI and ONI, river discharge) are not reachable from this environment.

## 12 December 2026 — nb03

- **A real-series window must hold at least as many samples as the classifier's points**, so the window grid each series covers depends on its sampling rate and on `n`.
- **A switch point is marked censored** when irregular_osc already holds at the shortest usable window. A censored switch gives only an upper bound, and moves measured from it are lower bounds.
- **Every vocabulary gets a noise control** (white and red noise through it) before its far field is read, because at 64 points with 2x cycles noise reads seasonal (P2-F15).
- **τ for a real series is the periodogram peak** in a band around its known cycle, measured before any prediction.
- **The window grid runs to about 316τ** where a series is long enough (the tide).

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
