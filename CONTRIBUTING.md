# Contributing

- Open an issue with the battery and hypothesis you want to improve.
- Pre-register experiments for substantial changes (see `PREREGISTRATION.md`).
- Follow PEP8; include tests or smoke scripts.
- If modifying the E/Cpx/G/R/S/T batteries, include an ethics impact note.

## Dev setup

```
pip install -r requirements-dev.txt
pytest tests/ -v
```

This runs the fast, offline battery + geometry tests. Real-model integration tests are opt-in
(`VERSEC_RUN_INTEGRATION=1 pytest tests/ -v`) since they download multi-GB weights.
