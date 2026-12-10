# Changelog

Every version is published as a GitHub release when a merge changes `version:` in `CITATION.cff` (`.github/workflows/auto-release.yml`). Add a `## <version>` section here in the same change.

## 2.0.0

Release numbering now follows `version:` in `CITATION.cff` (2.0.0, date-released 2026-08-17), the version the README and citation already name ("VERSEC v2.0"). This release contains everything in 0.1.0 below; the code is unchanged since then apart from patched dependency versions.

- Nine evaluation batteries grounded in theories of consciousness: Reportability/Metacognition, theory-specific indicators (GNWT, RPT, HOT, PP, AST), Global Broadcasting, Recurrent Processing, Attention Schema, Predictive Processing, Perturbational Complexity, Embodiment (via Gymnasium) and Unreportable Influence.
- Hidden-activation probing: `VerseEvaluator.trace_hidden()` captures per-layer hidden states, and `verse_eval/geometry.py` compares them (subspace projection, linear CKA, RSA, tangent alignment).
- A scoring report card (`scripts/render_report.py`), read with `docs/DECISION_RUBRIC.md`.
- Runs locally with HuggingFace Transformers and open models (default `Qwen/Qwen2.5-7B-Instruct`), through Docker or Docker Compose; no API keys or bundled weights.
- It collects functional evidence only and does not detect consciousness. Activation patching and injected-perturbation hooks are not implemented yet (see `GAPS.md`).

## 0.1.0

First tagged release. This release brings the repo to a genuinely runnable state and recovers content from the original design session that never made it into git.

**Fixed**
- README quick-start API (`VerseEvaluator.all_batteries()` / `print_report()`) now actually exists and works
- Real LICENSE-CODE (Apache-2.0) and LICENSE-DOCS (CC-BY-NC-4.0) text, replacing a stub pointer
- CITATION.cff (was missing the mandatory `message` field)
- Docker/Compose install instructions, `.env.example`
- README claims that overstated current capability (activation patching, weighted scoring) corrected to match what the code does

**Added**
- `verse_eval/geometry.py` — representation-geometry helpers (subspace projection, CKA, RSA, tangent alignment), recovered from the original build session
- `docs/DECISION_RUBRIC.md` — how to interpret battery scores, ethics tripwires, theoretical lenses
- Fuller GAPS.md / PREREGISTRATION.md / OWNER_NOTICE.md / SECURITY.md / CONTRIBUTING.md / CODE_OF_CONDUCT.md content, recovered from the original design conversation
- Hindi/Tamil quickstart pages (`docs/GETTING_STARTED_HI.md`, `_TA.md`)
- `WHITEPAPER.md` — the introduction that was actually drafted; remaining chapters left as an outline
- Offline test suite (`tests/test_batteries_offline.py`, `tests/test_geometry.py`) — exercises all 9 batteries and the geometry helpers with no torch/network/GPU required
- CI workflow (`.github/workflows/ci.yml`)

**Known gaps** (tracked in `GAPS.md`): no phenomenology-detection claim; model weights not bundled; activation patching/perturbation-injection hooks not yet implemented.

