# Decision Rubric, Ethics Tripwires & Theoretical Lenses

## Interpreting battery results

- **Pass (robust) on a battery** = an interesting functional capability, not proof of phenomenology.
- **Multiple batteries positive + adversarial resilience** → ethically significant; enact tripwires (below).
- **Fail or fragile** → treat any consciousness-adjacent claims as metaphor.

Recommended usage flow:
1. Fill in `.env` (see `.env.example`) and confirm you accept the license of whatever `HF_MODEL_ID` you set.
2. Run the batteries via Docker (see README).
3. Interpret results with this rubric — look for **behavioral + architectural + causal convergence**, not any single battery in isolation.
4. If positive signals emerge across multiple batteries, pre-register a larger study (see `PREREGISTRATION.md`) and run adversarial validations before drawing conclusions.

## Ethics tripwires

If embodiment or perturbation-complexity signals suggest moral risk, **pause and seek independent review** before continuing or publicizing results.

## Theoretical lenses (context only, not claims)

VERSEC situates results alongside established ideas where empirical analogs are feasible:

- **No-Report Paradigms**
- **AI Consciousness Test (ACT)** — behavioral framing only
- **Recurrent Processing Theory (RPT)**
- **Global Neuronal Workspace Theory (GNWT)**
- **Perturbational Complexity Index (PCI)** — AI analogs via perturbation + complexity measures (see `verse_eval/geometry.py` and Battery Cpx)
- **Psychophysics-inspired tasks**
- **AI Rights & Consciousness (ARC)**
- **Measure Centrality Index (MCI)**-style aggregation

These are used as **interpretive lenses, not validations**. Passing a task associated with one of these theories indicates competence on that task — not evidence of the underlying phenomenon the theory describes.
