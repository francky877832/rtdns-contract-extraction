# Training reproduction guide

The notebooks retain every original source cell. Their saved outputs were removed to avoid distributing contract excerpts and bloated figures. Selected numeric outputs are retained under results/. Source hashes in provenance/source_hashes.json are for the original private notebooks; cleaned notebooks have different file hashes.

## Prerequisites

- Kaggle GPU for training (historical CUDA environment reported PyTorch 2.11.0+cu130 and Transformers 4.57.1); CPU for preprocessing and archived numerical audit.
- Obtain official CUAD / ContractNLI data and CUAD evaluator code; see DATA_AVAILABILITY.md.
- Use the original notebook input paths or explicitly set DATA_DIR, CUAD_REPO, MODEL_NAME, OUTPUT and CACHE_INPUT. Match evaluator fingerprints (configs/cuad/official_code_hashes.json). Do not load untrusted pickle or torch files.
- The provided requirements.txt is a dependency guide, not a complete environment lock: other exact dependency versions were not fully recovered.

## Recommended order

1. Open the matching notebook individually. Start a clean session, configure inputs and an isolated output directory. Read the configuration and the archived split settings.
2. Execute configuration, document partitioning, features, sampler and CPU preflight sections. Verify protocol IDs, category counts, split fingerprints, and expected budgets. Do not inspect test labels during model selection.
3. Inspect the training definitions and launchers, including restore cells. Skip unrelated historical restoration, exploratory variants and final-static-only overrides for the principal comparison. Select seeds 42–45 and only global_dynamic, filtered_dynamic, rtdns. Do not overwrite historical outputs.
4. Run the principal training for four epochs after CPU audit. The expected optimizer updates per run are CUAD 1,684 and ContractNLI 2,864. Keep run manifests, epoch IDs, DCANS records, model configs and checkpoints.
5. Evaluate dev first with the verified CUAD evaluator. Review the prespecified protocol, then enable final test explicitly. For ContractNLI, ensure the one exact duplicate is excluded, leaving 122 test documents. Evaluate against identical held-out documents for every method and seed.
6. Archive numerical scores, curves, histories, predictions (subject to redistribution rights), manifests and environment. Label any new training or evaluation as a reproduction run, not a historical run.
7. Compare new outputs separately with the existing saved results. Numerical equality is not guaranteed even with the same seed and software, especially across GPUs.

## Configuration caveats

CUAD's local notebook snapshot contains a mix of campaign and recovery cells, including late restoration and a separate Global Static override. ContractNLI's local notebook includes hard-coded backup restoration and launchers that set RUN_TRAINING and RUN_TEST to True. Do not Run All. Recovery of the exact fixed historical notebook versions and schedule arrays is an outstanding step. See the pinned Kaggle versions and configs/ for the current record.

## Static comparison

Global Static was run separately after the main dynamic campaign. Do not use partially recovered static rows in the paired principal comparison. Record its source snapshot separately if reproducing it.
