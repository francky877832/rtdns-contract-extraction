# RTDNS — Negative example selection for legal contract information extraction

Research reproducibility package for the unpublished manuscript **Beyond Random Negative Sampling: A Controlled Study of Negative Example Selection for Legal Contract Information Extraction**, prepared for submission to *Natural Language Processing* (Cambridge University Press).

Research team: Numan Çelebi, Tuğrul Taşcı, Francky Ronsard SAAH (Sakarya University, Department of Information Systems Engineering). Corresponding author: Francky Ronsard SAAH — [ORCID 0009-0008-5199-0207](https://orcid.org/0009-0008-5199-0207).

**Status:** author-review package. Not a published article, not an independently rerun experiment. Author approval and redistribution licences must be confirmed before changing the GitHub repository from private to public.

## Research scope

- **CUAD-11:** controlled experiment using the 11 categories with the largest number of positive fitting-partition contracts, selected from 41 original categories. Not a full-CUAD benchmark result.
- **ContractNLI-17:** second corpus, all 17 original hypotheses, adapted to extractive evidence recovery rather than the original NLI label-classification task. The original training set is split into fit/reference/dev (339/42/42 documents); the official test partition has 123 documents, reduced to 122 after removing one exact train/test duplicate. Official dev is not used.
- Both corpora: RoBERTa-base, 4 seeds (42–45), 3 principal methods, 4 epochs. Global Dynamic, Filtered Dynamic and RTDNS are the original matched experiment. Global Static was trained separately later and is supplementary.
- RTDNS (TDNS + DCANS) changes the selected negative examples, not the model architecture or loss. It uses additional labeled-reference information and computation. No isolated component-ablation experiment is claimed.

## Contents

| Location | Contents |
| --- | --- |
| `notebooks/` | Two archived development notebook source snapshots, unchanged cell source; outputs and execution metadata removed. |
| `configs/` | Original CUAD protocol, evaluator hashes, test lock and split manifest; both notebook-derived training configurations. |
| `results/run_metrics.csv` | All 48 original principal dev/test run evaluations, original numerical precision. |
| `results/cuad/` | Combined curves, category scores, training histories; ZIP of 104 original numeric artifacts. |
| `results/contractnli/` | Full-precision numerical evaluations and selected historical numeric/audit console records. |
| `results/static/` | Verified supplementary static results (all four CUAD test seeds; ContractNLI seed 42 dev and test only). |
| `provenance/` | Exact source links, historical archive identifiers, hashes, checks against online output. |
| `scripts/` | Dependency-free audit and table regeneration from archived results. |
| `DATA_AVAILABILITY.md` | Sources, materials included/excluded, known limitations. |
| `LICENSE_STATUS.md` | Licensing checks before public release. |
| `SHA256SUMS.txt` | File integrity manifest for this package. |

## Reproduce the primary result tables (CPU only)

From the repository root, Python 3.10+:

```sh
python scripts/verify_results.py
python scripts/reproduce_tables.py
```

The first command checks archived-result consistency and the matched design, without a GPU or external downloads. The second prints mean ± sample SD in percent, paired AUPR differences, and exact two-sided paired sign-flip p-values. These are recomputations of saved results, not reruns of model training.

## Training and evaluation

Read [REPRODUCING_TRAINING.md](REPRODUCING_TRAINING.md) before using the notebooks. **Do not Run All:** historical cells include restore operations, enabled training/evaluation launchers, data paths that must be adapted, and a locked test protocol. Some exact historical checkpoints and sampling artifacts must still be retrieved. A fresh end-to-end run is not certified by this package.

## Main test results (pooled AUPR, %)

| Corpus | Global Dynamic | Filtered Dynamic | RTDNS |
| --- | ---: | ---: | ---: |
| CUAD-11 | 66.31 ± 1.03 | 67.26 ± 0.80 | 68.91 ± 0.65 |
| ContractNLI-17 | 59.96 ± 0.88 | 60.24 ± 0.76 | 61.64 ± 0.57 |

RTDNS has a positive paired test difference in all four seeds against both controls in each corpus. The exact two-sided sign-flip tests with four matched seeds do not establish statistical significance at 5%. Generalization beyond these settings is untested.

## Citing

When available, cite the final article and the frozen repository release or archival DOI. No DOI or publication status is claimed yet. See [DATA_AVAILABILITY.md](DATA_AVAILABILITY.md) for dataset citations.

## Release checklist

1. Create a private repository and upload the **contents** of this folder.
2. Confirm with all authors that source code, results and public release are authorized. Establish licences; see LICENSE_STATUS.md.
3. Recover remaining available artifacts from the pinned Kaggle sources, validate them, and update the availability inventory.
4. Run the two audit commands, publish a tagged release and preferably archive it in a persistent repository (e.g. Zenodo).
5. Insert the real release link/DOI and any remaining access limitations into the manuscript's Data Availability Statement before submission.
