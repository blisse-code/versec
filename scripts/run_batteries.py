#!/usr/bin/env python3
import argparse, os, json
from pathlib import Path
from verse_eval.core import VerseEvaluator
from verse_eval.batteries import BATTERY_REGISTRY

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--batteries", default=",".join(BATTERY_REGISTRY.keys()))
    args = ap.parse_args()
    outdir = Path("reports"); outdir.mkdir(exist_ok=True, parents=True)
    ev = VerseEvaluator()
    results = {}
    for tag in [x.strip() for x in args.batteries.split(",")]:
        B = BATTERY_REGISTRY.get(tag)
        if B is None:
            print(f"Unknown battery tag: {tag}"); continue
        inst = B(ev); results[inst.name] = float(inst.run())
    with (outdir/"summary.json").open("w", encoding="utf-8") as f: json.dump(results, f, indent=2)
    print("Done. See reports/summary.json")

if __name__ == "__main__": main()
