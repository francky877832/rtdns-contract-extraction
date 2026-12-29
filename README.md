# RTDNS — Negative Example Selection for Legal Contract Information Extraction

Research materials for **Beyond Random Negative Sampling: A Controlled Study of Negative Example Selection for Legal Contract Information Extraction**.

Numan Çelebi, Tuğrul Taşcı, Francky Ronsard SAAH — Department of Information Systems Engineering, Sakarya University, Türkiye.

Corresponding author: Francky Ronsard SAAH ([ORCID 0009-0008-5199-0207](https://orcid.org/0009-0008-5199-0207)).

## Experimental design

RTDNS combines temporal diversification (TDNS) and directional confusion-aware negative sampling (DCANS) for extractive contract information recovery. All methods use RoBERTa-base, the same fitting/reference/development partitions, four random seeds (42–45), four training epochs, and a matched number of positive and negative training windows within each corpus.

| Setting | Corpus coverage | Fitting / reference / dev | Test |
| --- | --- | --- | --- |
| CUAD-11 | 11 of 41 clause categories, selected by training-partition frequency | 325 / 41 / 42 contracts | 102 contracts |
| ContractNLI-17 | All 17 hypotheses, adapted to evidence-span extraction | 339 / 42 / 42 contracts | 122 contracts after removing one exact train/test duplicate |

The results concern extractive evidence recovery, not the full CUAD benchmark or the original three-way ContractNLI classification task.

### Sampling methods

| Method | Negative sampling strategy |
| --- | --- |
| Global Static | A uniform global negative subset selected once and reused across epochs. |
| Global Dynamic | A new uniform global negative subset each epoch. |
| Filtered Dynamic | A new random subset each epoch from the annotation-filtered candidate pool. |
| RTDNS | Annotation-filtered sampling with temporal diversification and directional confusion-aware redirection. |

The three dynamic methods form the original matched campaign. Global Static was trained separately as a retrospective baseline using the same protocol and matched training budget. RTDNS uses additional labeled-reference information and probe computation.

## Results

Pooled area under the precision–recall curve (AUPR), mean ± sample standard deviation in percent over four seeds.

| Method | CUAD-11 dev | CUAD-11 test | ContractNLI-17 dev | ContractNLI-17 test |
| --- | ---: | ---: | ---: | ---: |
| Global Static | 63.33 ± 0.24 | 66.69 ± 0.44 | 69.28 ± 0.56 | 59.03 ± 0.71 |
| Global Dynamic | 63.62 ± 1.00 | 66.31 ± 1.03 | 70.07 ± 1.39 | 59.96 ± 0.88 |
| Filtered Dynamic | 63.71 ± 1.32 | 67.26 ± 0.80 | 71.16 ± 0.37 | 60.24 ± 0.76 |
| RTDNS | **65.27 ± 1.31** | **68.91 ± 0.65** | **72.78 ± 1.04** | **61.64 ± 0.57** |

RTDNS improves mean pooled test AUPR by 1.66 and 1.39 percentage points over Filtered Dynamic on CUAD-11 and ContractNLI-17, respectively. The positive paired test differences against both dynamic controls are consistent across four seeds; exact two-sided sign-flip tests do not establish significance at the 5% level. The static comparison is descriptive and retrospective.

All 64 development/test evaluation records (4 methods × 4 seeds × 2 corpora × 2 splits) are available in [results/run_metrics.csv](results/run_metrics.csv). The Results table is derived from saved evaluation scores, not an independent model-training replication.

## Repository

| Path | Contents |
| --- | --- |
| notebooks/ | Implementation and analysis notebook source snapshots. |
| configs/ | Experiment settings, CUAD split manifest and evaluator hashes. |
| results/run_metrics.csv | Full numerical evaluation table for all four methods. |
| results/cuad/ | CUAD dynamic campaign numerical artifacts, curves, categories and histories. |
| results/contractnli/ | ContractNLI dynamic campaign full-precision scores and recorded numerical diagnostics. |
| results/static/ | All 16 Global Static evaluation records and 32 epoch history records from the original saved Kaggle notebook outputs. |
| provenance/ | Versioned Kaggle sources, evaluation audit and file fingerprints. |
| scripts/ | CPU-only result validation and result-table computation. |

## Reproducing evaluation summaries

Python 3.10 or later. The following scripts require only the Python standard library:

```bash
python scripts/verify_results.py
python scripts/reproduce_tables.py
```

See [REPRODUCING_TRAINING.md](REPRODUCING_TRAINING.md) for the experimental environment and training protocol, including the separate static notebook versions. Full model-training reproduction has not been independently executed.

## Data and software

- [CUAD](https://github.com/The-Atticus-Project/cuad)
- [ContractNLI](https://stanfordnlp.github.io/contract-nli/)
- [RoBERTa-base](https://huggingface.co/FacebookAI/roberta-base)
- [Data availability and versioned Kaggle resources](DATA_AVAILABILITY.md)
- [All 32 trained model checkpoints: exact Kaggle versions and paths](provenance/checkpoint_manifest.csv). Model weights remain in the versioned Kaggle outputs rather than being duplicated on GitHub.

The original source code and analysis scripts are licensed under the [MIT License](LICENSE). Original datasets, pretrained models, third-party resources and research-result artifacts are not relicensed by this software licence.

## Citation

Repository citation metadata are provided in [CITATION.cff](CITATION.cff).
