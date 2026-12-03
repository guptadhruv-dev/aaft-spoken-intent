# Attention-Augmented Fine-Tuning (AAFT) for Spoken Instruction Understanding

Does supervising a model's attention toward the words that carry each slot (action, object, location)
improve spoken instruction understanding and generalization, and does it help more with LoRA?

AAFT concentrates attention on the target words on every test set. It strongly
improves generalization to unseen action–object–location combinations: +29.3 and +23.4 pp joint
accuracy with full fine-tuning, and +16.8 and +18.7 pp with LoRA, on two independent held-out splits.
It does not change accuracy where models are already near ceiling, and it has no consistent effect on
unseen phrasings. The full results and limitations are in the **Findings** section of
`experiments.ipynb`.

## Repository

| Path | Contents |
|---|---|
| `experiments.ipynb` | data, model, AAFT loss, training, evaluation, results and findings, executed with all outputs |
| `preprocess/` | How the attention targets were built (forced alignment, slot rules, QC). See `preprocess/README.md` |
| `outputs/<benchmark>/seed<k>/<setting>_lambda<λ>/result.json` | Every training run's configuration, per-epoch history, best validation metrics and cost |
| `outputs/<benchmark>/eval_<split>/*.csv` | Test metrics, span-masking and noise results for every final run |
| `outputs/figures/` | Figures shown in the notebook |
| `outputs/notebooks/` | Execution logs of the original per-benchmark training jobs (an earlier, one-benchmark-per-run layout of the same code) |
| `slurm/run_notebook.sbatch` | Job script used on IU Quartz (1× NVIDIA H100) |
| `requirements.txt` | Pinned Python 3.12 environment |

Not in git:
- the Fluent Speech Commands audio, which is licensed and must be placed at `data/wavs/speakers/...`;
- model checkpoints (`model.pt`, about 11 GB);
- job logs.

## Reproducing

```bash
pip install -r requirements.txt
```

Running the notebook loads finished runs from `outputs/` (`result.json`) and finished evaluations
(`eval_*/*.csv`) instead of recomputing them. To retrain from scratch, remove those files, then run the
notebook top to bottom.

```bash
sbatch -A students slurm/run_notebook.sbatch
```

The full run is 80 training runs (16 per benchmark) and evaluation on 7 test sets. It takes about 10
GPU-hours on an H100. The attention-example figure needs the checkpoints.

## Method

- **Model**: HuBERT Base (`facebook/hubert-base-ls960`, pinned revision) with one attention-pooling
  head and one classifier per slot.
- **Settings**:
  - full fine-tuning of the transformer, with the CNN front end frozen;
  - the same plus AAFT;
  - LoRA (r = 8 on the 24 query/value projections);
  - LoRA plus AAFT.
- **Loss**: `L = L_cls + λ · L_attn`.
  - `L_cls` is the mean cross-entropy over slots.
  - `L_attn` is `-log(attention mass on the slot's target frames)`, averaged over slots that have
    targets.
  - Recordings whose alignment failed QC keep `L_cls` only.
- **Protocol**:
  - λ ∈ {0.1, 0.5, 1.0} is chosen on validation joint accuracy with seed 13. All settings then run
    with seeds 13, 42 and 43.
  - Batch size 32, AdamW with warmup and linear decay. Encoder LR 2e-5 (full) or 1e-4 (LoRA), head LR
    1e-3.
  - Early stopping on validation joint accuracy (patience 3, at most 20 epochs). bf16 on the GPU.
- **Benchmarks**:
  - the original FSC split;
  - the MASE *Unseen* and *Challenge* splits (unseen-phrasing and unseen-speaker tests, Arora et al.
    2021);
  - two held-out-combination splits built in the notebook (whole intents held out, every slot value
    kept in training, seeds 13 and 4, no shared test intents).
- **Evaluation**:
  - per-slot and joint accuracy;
  - attention mass on target frames compared with uniform attention;
  - span masking: zeroing the target words against an equally long stretch of non-target speech;
  - white-noise robustness;
  - trainable parameters, peak GPU memory and training time.
