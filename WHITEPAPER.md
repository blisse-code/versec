# VERSEC — Whitepaper (Draft)

**Status: in progress.** Only the Introduction below was drafted as prose during the design
sessions for this project; the remaining chapters exist only as an outline. They are listed
here as placeholders rather than invented, so this document doesn't claim more than was
actually written. Sections are tagged by voice, per the authoring discipline used while
drafting: **H** = human (Blisse Code), **A** = AI-scaffolded, **H+A** = collaborative.

## Front Matter
Title Page · Executive Summary · Table of Contents — *not yet drafted*

## Chapter 1 — Introduction

*(H: the opening framing and the critique of hype/skepticism extremes; A: the citation of
Raschka's LLM-evaluation taxonomy; H+A: the architecture-intro closing.)*

> When I imagine AI becoming conscious, I see it as a mind that "thinks twice" — weighing right
> and wrong, pulling from past experience, and pausing before action. That's the metaphor that
> grounds VERSEC v2.0: a framework for detecting early signals, not claiming proofs. In current
> AI discourse, we oscillate between hype (LLMs will "wake up") and skepticism (they're just
> statistics). But both extremes miss nuance. Raschka's survey of LLM evaluation outlines that
> single-method tests (multiple choice, verifiers, judge models) are brittle — only through
> hybrid evaluation do we approach robustness. His insight supports VERSEC's multi-battery,
> multi-method architecture. VERSEC stands at the intersection of design sensibility and
> scientific rigor. It asks: if a system ever nears consciousness, how would we see responsibly?
> We do so by probing reportability, broadcast, recurrence, schema, predictive gaps, perturbation
> complexity, and embodiment signals. Each probe is weak alone; together they triangulate. This
> paper lays out how VERSEC is built, how to run it, how to interpret what it shows — always with
> the humility that functional signals ≠ phenomenality.

## Chapter 2 — Theoretical Framework *(outline only)*
GNWT, RPT, HOT, Predictive Processing, AST, PCI, embodiment coupling, the "indicator report
card" concept. See `docs/DECISION_RUBRIC.md` for the interpretive-lenses summary that survived
into the shipped docs.

## Chapter 3 — VERSEC Architecture *(outline only)*
Design principles (local/privacy-first/open-weight), the nine batteries, relation-vector
geometry algorithms (`verse_eval/geometry.py`), the Docker workflow.

## Chapter 4 — Case Study *(outline only)*
Running on Qwen2.5-7B, example outputs, decision-rubric walkthrough.

## Chapter 5 *(outline only, unlabeled in the original draft)*

## Chapter 6 — Governance & Ethics *(outline only)*
Why no single indicator proves consciousness, the multi-path convergence rule, governance
triggers, ethics tripwires. See `docs/DECISION_RUBRIC.md`.

## Chapter 7 — Validation & Adversarial Testing *(outline only)*
Red-teaming, ablations/lesioning, no-report protocols, longitudinal convergence.

## Chapter 8 — Limitations & Gaps *(outline only)*
Compute limits, embodiment bottlenecks, human-ascription bias. See `GAPS.md`.

---
A companion Medium article was planned to follow completion of this document — see
[Medium](https://blisse-code.medium.com/) for published writing in the meantime.
