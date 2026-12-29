"""Recompute primary tables from the original saved scores; no training."""
import csv
import itertools
import statistics
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
DYNAMIC_METHODS = ("global_dynamic", "filtered_dynamic", "rtdns")
METHODS = ("global_static", *DYNAMIC_METHODS)
CORPORA = ("CUAD-11", "ContractNLI-17")
SEEDS = (42, 43, 44, 45)
METRICS = ("aupr", "p80", "p90", "max_recall")

def read_scores():
    with (ROOT / "results/run_metrics.csv").open(newline="") as f:
        rows = list(csv.DictReader(f))
    return {(r["corpus"], r["split"], r["method"], int(r["seed"])):r for r in rows}

def sign_flip_p(differences):
    actual = abs(sum(differences))
    perm = itertools.product((-1, 1), repeat=len(differences))
    totals = [abs(sum(s*x for s,x in zip(signs,differences))) for signs in perm]
    return sum(t >= actual - 1e-12 for t in totals)/len(totals)

def main():
    scores=read_scores()
    for corpus in CORPORA:
        for split in ("dev","test"):
            print(f"\n{corpus} | {split} | %, mean +/- sample SD")
            print("method                 AUPR             P@80R            P@90R            max recall")
            for method in METHODS:
                cols = []
                for m in METRICS:
                    vals = [100*float(scores[corpus,split,method,s][m]) for s in SEEDS]
                    cols.append(f"{statistics.mean(vals):.2f} +/- {statistics.stdev(vals):.2f}")
                print(f"{method:18s}", " | ".join(cols))
            for baseline in DYNAMIC_METHODS[:2]:
                d = [100*(float(scores[corpus,split,"rtdns",s]["aupr"])-float(scores[corpus,split,baseline,s]["aupr"])) for s in SEEDS]
                print(f"RTDNS vs {baseline}: mean={statistics.mean(d):+.4f} pp, SD={statistics.stdev(d):.4f}, per seed={[round(x,4) for x in d]}, exact two-sided p={sign_flip_p(d):.4f}")
    print("\nGlobal Static is displayed as a retrospective descriptive baseline, separate from the principal paired tests.")
if __name__ == "__main__":
    main()
