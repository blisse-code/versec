# Changelog

Every version is published as a GitHub release when a merge changes the version in `VERSION` (`.github/workflows/auto-release.yml`). Add a `## <version>` section here in the same change.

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

