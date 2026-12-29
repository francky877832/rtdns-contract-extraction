"""Check that this package's saved numerical records are internally consistent."""
import csv
import hashlib
import json
import math
import statistics
import zipfile
from pathlib import Path
from reproduce_tables import ROOT, CORPORA, METHODS, DYNAMIC_METHODS, SEEDS, METRICS, read_scores

def read_csv(path):
    with path.open(newline="") as f:
        return list(csv.DictReader(f))

def main():
    rows=read_csv(ROOT/"results/run_metrics.csv")
    scores=read_scores()
    expected={(c,s,m,k) for c in CORPORA for s in ("dev","test") for m in METHODS for k in SEEDS}
    assert len(rows)==len(scores)==len(expected)==64 and set(scores)==expected
    for row in rows:
        for field in METRICS:
            value=float(row[field])
            assert math.isfinite(value) and 0<=value<=1
    with zipfile.ZipFile(ROOT/"results/cuad/original_numeric_artifacts.zip") as z:
        assert z.testzip() is None
        assert len(z.namelist())==104
        for seed in SEEDS:
            for method in DYNAMIC_METHODS:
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
    static=read_csv(ROOT/"results/static/global_static_run_metrics.csv")
    assert len(static)==16
    assert {(r["corpus"], r["split"],int(r["seed"])) for r in static}=={(c,s,k) for c in CORPORA for s in ("dev","test") for k in SEEDS}
    for r in static:
        row=scores[r["corpus"],r["split"],"global_static",int(r["seed"])]
        for m in METRICS:
            assert float(r[m])==float(row[m])
        assert row["campaign"]=="retrospective_static"
    assert sum(r["campaign"]=="principal_dynamic" for r in rows)==48
    assert sum(r["campaign"]=="retrospective_static" for r in rows)==16
    epochs=read_csv(ROOT/"results/static/training_history.csv")
    assert len(epochs)==32
    assert {(r["corpus"],int(r["seed"]),int(r["epoch"])) for r in epochs}=={(c,k,e) for c in CORPORA for k in SEEDS for e in range(1,5)}
    for r in epochs:
        assert int(r["updates"])==int(r["epoch"])*(421 if r["corpus"]=="CUAD-11" else 716)
        assert int(r["tdns"])==int(r["dcans"])==0
    for corpus,split,mean,sd in [("CUAD-11","dev",63.33,.24),("CUAD-11","test",66.69,.44),("ContractNLI-17","dev",69.28,.56),("ContractNLI-17","test",59.03,.71)]:
        vals=[float(r["aupr"])*100 for r in static if r["corpus"]==corpus and r["split"]==split]
        assert round(statistics.mean(vals),2)==mean and round(statistics.stdev(vals),2)==sd
    print("PASS: 64 evaluations (48 original dynamic, 16 retrospective static); 144 prior online metric checks.")
    print("PASS: 16 static evaluation records and 32 static training epoch records; all four static mean/SD values verified.")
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
