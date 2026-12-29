# Data and code availability

This file is an inventory, not a claim that an external repository has already been published.

## Original datasets

- CUAD: Hendrycks et al. (2021), *CUAD: An Expert-Annotated NLP Dataset for Legal Contract Review*. Official repository: https://github.com/The-Atticus-Project/cuad . This study uses a selected 11-category subset; see configs/cuad/protocol.json.
- ContractNLI: Koreeda and Manning (2021), *ContractNLI: A Dataset for Document-level Natural Language Inference for Contracts*. Official project: https://stanfordnlp.github.io/contract-nli/ . All 17 hypotheses are adapted to extractive evidence recovery; the test set is decontaminated as documented in the notebook.
- RoBERTa-base: https://huggingface.co/FacebookAI/roberta-base .

Raw contracts, model weights, per-document predicted passages and feature caches are not redistributed in this package. Obtain data and base model from the original sources according to their terms.

## Historical experiment sources

| Corpus / campaign | Source | Verified availability |
| --- | --- | --- |
| CUAD-11 dynamic | https://www.kaggle.com/datasets/jira877832/cuad11-final-results-3-methods4seeds (v1) | Protocol identifier and 12 dev metrics records match the corrected local archive. Numeric test records recovered from local original ZIP. |
| CUAD-11 static | https://www.kaggle.com/code/jira877832/cuad-true (v29) | Four Global Static test AUPR records; no complete static raw record verified. |
| CUAD-11 sampling audit | https://www.kaggle.com/code/jira877832/cuad-true/output?scriptVersionId=381226649 (v30) | Negative retention audit located. |
| ContractNLI-17 dynamic | https://www.kaggle.com/code/saahfranckyronsard/contractnli-17/output?scriptVersionId=376875173 (v18) | 24 original metric rows match notebook at 6-digit precision. Full precision recovered from saved notebook cells. Original 83.04 MB ZIP visible; not downloaded/verified in full. |
| ContractNLI-17 static | https://www.kaggle.com/code/saahfranckyronsard/contractnli-17/output?scriptVersionId=381528181 (v19) | Separate Global Static seed 42 dev/test metric previews verified, other seeds not independently checked. |

Protocol labels: CUAD-11 `62c1b2de8f52cd467a09`; ContractNLI-17 `352a250640187c927a36`. These are experiment identifiers, not Kaggle version identifiers.

## Remaining limitations

- CUAD-11 original local corrected archive contains predictions, but they are not redistributed here. The public Kaggle dataset's licence is shown as Unknown.
- Full ContractNLI dynamic archive and all model files not independently recovered, validated or redistributed. A model file for RTDNS seed 42 was visible.
- Exact archived ContractNLI manifest is visible on Kaggle but is not included as a verified original byte-level copy; the package supplies configuration transcribed from the notebook, protocol ID and split counts.
- Static full four-seed raw predictions/metrics not completely recovered. Static results are kept apart from the primary comparison.
- Source notebooks include historical restore and experiment-specific paths. They document the implementation but are not claimed as one-click runnable snapshots of the exact original training versions.
- A repository release and persistent identifier do not yet exist.

## Cambridge submission

The journal requires a manuscript data availability statement and encourages sharing code/models through durable repositories. See https://www.cambridge.org/core/journals/natural-language-processing/information/journal-policies/research-transparency . Before submission, replace planned-deposit language in the manuscript with the URL and identifier of the actual release and an accurate description of unavailable materials. The verification here establishes consistency of archived aggregate results, not independent reruns or complete model reproducibility.
