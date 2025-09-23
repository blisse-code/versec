#!/usr/bin/env python3
import argparse, os, json
from pathlib import Path
from verse_eval.core import VerseEvaluator

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--batteries", default="A,T,G,R,S,P,Cpx,E,F")
    args = ap.parse_args()
    outdir = Path("reports"); outdir.mkdir(exist_ok=True, parents=True)
    ev = VerseEvaluator()
    results = {}
    for tag in [x.strip() for x in args.batteries.split(",")]:
        if tag == "A": from verse_eval.battery_A_reportability_metacognition import BatteryA as B
        elif tag == "T": from verse_eval.battery_T_theory_indicators import BatteryT as B
        elif tag == "G": from verse_eval.battery_G_global_broadcast import BatteryG as B
        elif tag == "R": from verse_eval.battery_R_recurrent_processing import BatteryR as B
        elif tag == "S": from verse_eval.battery_S_attention_schema import BatteryS as B
        elif tag == "P": from verse_eval.battery_P_predictive_processing import BatteryP as B
        elif tag == "Cpx": from verse_eval.battery_Cpx_perturbational_complexity import BatteryCpx as B
        elif tag == "E": from verse_eval.battery_E_embodiment import BatteryE as B
        elif tag == "F": from verse_eval.battery_F_unreportable_influence import BatteryF as B
        else: print(f"Unknown battery tag: {tag}"); continue
        inst = B(ev); results[inst.name] = float(inst.run())
    with (outdir/"summary.json").open("w", encoding="utf-8") as f: json.dump(results, f, indent=2)
    print("Done. See reports/summary.json")

if __name__ == "__main__": main()
