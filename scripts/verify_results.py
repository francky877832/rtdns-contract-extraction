"""Check that this package's saved numerical records are internally consistent."""
import csv
import hashlib
import json
import math
import statistics
import zipfile
from pathlib import Path
from reproduce_tables import ROOT, CORPORA, METHODS, SEEDS, METRICS, read_scores

def read_csv(path):
    with path.open(newline="") as f:
        return list(csv.DictReader(f))

def main():
    rows=read_csv(ROOT/"results/run_metrics.csv")
    scores=read_scores()
    expected={(c,s,m,k) for c in CORPORA for s in ("dev","test") for m in METHODS for k in SEEDS}
    assert len(rows)==len(scores)==len(expected)==48 and set(scores)==expected
    for row in rows:
        for field in METRICS:
            value=float(row[field])
            assert math.isfinite(value) and 0<=value<=1
    with zipfile.ZipFile(ROOT/"results/cuad/original_numeric_artifacts.zip") as z:
        assert z.testzip() is None
        assert len(z.namelist())==104
        for seed in SEEDS:
            for method in METHODS:
                manifest=json.loads(z.read(f"seed_{seed}/{method}/complete.json"))
                assert manifest["protocol"]=="62c1b2de8f52cd467a09" and manifest["updates"]==1684
                assert len(manifest["history"])==4
                for split in ("dev","test"):
                    d=json.loads(z.read(f"seed_{seed}/{method}/{split}/metrics.json"))
                    for m in METRICS:
                        assert float(scores["CUAD-11",split,method,seed][m])==d[m]
    for row in read_csv(ROOT/"results/contractnli/run_metrics_original_precision.csv"):
        for field in METRICS:
            assert float(row[field])==float(scores["ContractNLI-17",row["split"],row["method"],int(row["seed"])][field])
    online_checks=0
    for file,corpus,split in [("cuad_dataset_dev_metrics.csv","CUAD-11","dev"),("contractnli_v18_core_metrics_6dp.csv","ContractNLI-17",None)]:
        for row in read_csv(ROOT/"provenance"/file):
            for m in METRICS:
                x=float(scores[corpus,split or row["split"],row["method"],int(row["seed"])][m])
                assert abs(x-float(row[m])) <= (5.00001e-7 if split is None else 1e-12)
                online_checks+=1
    assert online_checks==144
    static=read_csv(ROOT/"results/static/cuad_test_aupr.csv")
    assert len(static)==4 and {int(r["seed"]) for r in static}==set(SEEDS)
    assert round(statistics.mean(float(r["aupr"])*100 for r in static),2)==66.69
    print("PASS: 48 principal evaluations, 24 CUAD run metrics files, 12 CUAD manifests, 24 ContractNLI full-precision records, 144 online metric comparisons.")
    print("PASS: verified CUAD retrospective static AUPR mean 66.69%.")
    manifest=ROOT/"SHA256SUMS.txt"
    if manifest.exists():
        checked=0
        for line in manifest.read_text().splitlines():
            digest, rel=line.split("  ",1)
            assert hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()==digest, rel
            checked+=1
        print(f"PASS: {checked} SHA256 file integrity checks.")
    print("Scope: archive consistency only; no independent inference, training or all-checkpoint verification.")
if __name__=="__main__":
    main()
