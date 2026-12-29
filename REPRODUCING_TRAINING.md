# Experimental reproduction

## Environment

The recorded notebook environment used Transformers 4.57.1 and PyTorch 2.11.0+cu130. The notebooks use standard Python scientific libraries listed in requirements.txt. Their data paths refer to Kaggle resources and may require adjustment for other environments. The dependency file is a guide rather than a fully captured environment lock.

## Protocol

| Parameter | CUAD-11 | ContractNLI-17 |
| --- | --- | --- |
| Base model | RoBERTa-base | RoBERTa-base |
| Target categories | 11 | 17 |
| Seeds | 42, 43, 44, 45 | 42, 43, 44, 45 |
| Epochs | 4 | 4 |
| Max sequence length | 512 | 512 |
| Document stride | 256 | 256 |
| Physical batch size | 4 | 4 |
| Gradient accumulation | 8 | 8 |
| Learning rate | 3e-5 | 3e-5 |
| Positive windows per epoch | 6,730 | 11,449 |
| Negative windows per epoch | 6,730 | 11,449 |
| Optimizer updates per run | 1,684 | 2,864 |
| Protocol ID | `62c1b2de8f52cd467a09` | `352a250640187c927a36` |

## Workflow

1. Obtain the original datasets and model from the sources in DATA_AVAILABILITY.md.
2. Configure dataset, evaluator, model and output paths in the notebook. Match the recorded partition construction and evaluator fingerprints.
3. Construct the extractive QA features, verify the partition sizes and run the CPU preflight.
4. Train each method and seed independently with the fixed positive/negative window budget and optimizer update count. For Global Static the selected negative set is reused in all four epochs.
5. Evaluate the development partition before the test partition; preserve the test protocol lock and identical evaluation conditions across methods.
6. Record metrics, precision–recall curves, configurations, training histories and run provenance.

The source snapshots under notebooks/ include historical restoration and explicit training/evaluation launchers. They are not validated as single-command end-to-end executions. The fixed historical Global Static sources are the complete [CUAD v29 notebook](https://www.kaggle.com/code/jira877832/cuad-true?scriptVersionId=381091665) and [ContractNLI v19 notebook](https://www.kaggle.com/code/saahfranckyronsard/contractnli-17?scriptVersionId=381528181), which contain the separate training and evaluation cells.

The original dynamic campaign has 24 trained runs (three methods, four seeds, two corpora). The later static campaign has eight trained runs. The test comparison for the original three dynamic methods is analyzed separately from the retrospective static baseline.

## Reusing trained models

The [checkpoint manifest](provenance/checkpoint_manifest.csv) lists all 32 saved final-epoch Hugging Face model directories, with versioned Kaggle output URLs and paths to `model.safetensors` and `config.json`. Download the corresponding run's entire `model/` directory (including tokenizer files), preserving its corpus, method and seed. Load it with the notebook's recorded Transformers version using `AutoModelForQuestionAnswering.from_pretrained(model_dir)` and `AutoTokenizer.from_pretrained(model_dir)`. Follow the original notebook's split and evaluation protocol. File listings were verified; independent model loading and inference have not been executed.

## Numerical reproducibility

The two scripts in scripts/ check and recompute the reported numerical summaries without external dependencies. This is a reanalysis of archived evaluation scores; it does not rerun model training or independently evaluate all trained checkpoints.
