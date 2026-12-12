# Phase 2

Phase 2 starts fresh after the Phase 1 archive (notebooks 01–52). Notebooks are in the repo's [`notebooks_phase_2/`](https://github.com/sekarkrishna/xworld/tree/main/notebooks_phase_2) folder and are numbered from 01. Findings are labelled P2-F1, P2-F2, …

--8<-- "phase2_status.md"

## Aims and open questions

Agreed 12 December 2026. Every Phase 2 notebook should say which arc it serves.

### Objective

Find out how much of a shape belongs to the event itself and how much comes from the receptor and the scale it is seen at.

The end product is a map that predicts a series' shape class from three things: the system's structure, the observation window, and the receptor.

The objective comes from two ideas. The first is lightning and thunder: one event is seen as light and heard as sound only because of the receptors that pick it up. The second is a relational view of scale: z-scored fingerprints are already relations, so the open part is zoom. Phase 1 finding F186 showed that timescale decides class.

### Arc A: scale (about nb01 to nb08)

- Systems with a known characteristic timescale τ: synthetic ODEs first, then long real series such as sunspots, ENSO, CO2 and ECG.
- Sweep the window from 0.1τ to 100τ and track how the class moves.
- **Test:** do the class paths line up across systems when the window is measured in units of τ?

### Arc B: receptor (about nb09 to nb16)

The lightning and thunder question.

- First, one simulated process observed through different receptors: raw, envelope, event count, derivative.
- Then real pairs that read the same event, such as sunspot number vs solar radio flux, ENSO ONI vs SOI, and river discharge vs gauge height.
- **Test:** at matched windows, do the family and fine classes agree?

### Arc C: prediction (about nb17 onward)

- Pre-register the predicted class for held-out series from new domains, using only structure, window and receptor.
- Then measure and score the predictions.

### When Phase 2 is over

Phase 2 is over when all four hold:

1. **Scale:** the collapse test is clearly confirmed or refuted, with the reason written up.
2. **Receptor:** at least 5 real paired datasets are scored at family and fine level.
3. **Prediction:** at least 10 pre-registered held-out series are scored. 85% correct at family level or 70% at fine level counts as confirmed; anything lower is reported as it is.
4. **Write-up:** a Phase 2 summary is on this site.

**Stop rule:** if 3 notebooks in a row add nothing that changes the map, or Phase 2 reaches 30 notebooks, Phase 2 closes and the write-up covers what we have.

### Parked

Parked unless it serves an arc: composition mechanics, new audio or video pipelines, and the grokking work.

## How each notebook is documented

Every notebook gets one page under **Notebooks** with its question, the predictions written before running, the results, its findings and the next question. The findings list, the counts and the menu are generated from those pages, so nothing is counted by hand.
