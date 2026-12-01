"""FSC -> MFA alignment -> AAFT JSONL manifest + QC. Stages read each other's outputs from data/interim/<subset>/.

  python -I scripts/run_pipeline.py --subset pilot --stages corpus dict align build qc
  python -I scripts/run_pipeline.py --subset full  --stages all
"""
import argparse
import json
import sys
import time
from pathlib import Path

import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from aaft_prep import mfa  # noqa: E402
from aaft_prep.data import load_fsc  # noqa: E402
from aaft_prep.manifest import build_manifest  # noqa: E402
from aaft_prep.qc import run_qc  # noqa: E402

STAGES = ["corpus", "dict", "align", "build", "qc"]


def select_subset(df: pd.DataFrame, subset: str, cfg: dict, spans: dict) -> pd.DataFrame:
    if subset == "full":
        return df
    c = cfg["subsets"][subset]
    n, seed = c["n"], c["seed"]
    # one recording per non-explicit phrase, then random phrases, preferring new speakers
    flagged = [p for p, a in spans.items() if a["confidence"] != "explicit"]
    rest = [p for p in df.norm.drop_duplicates().sample(frac=1, random_state=seed) if p not in flagged]
    phrases = (flagged + rest)[:n]
    picked, used_spk = [], set()
    for i, p in enumerate(phrases):
        cand = df[df.norm == p].sample(frac=1, random_state=seed + i)
        fresh = cand[~cand.speaker_id.isin(used_spk)]
        row = (fresh if len(fresh) else cand).iloc[0]
        picked.append(row)
        used_spk.add(row.speaker_id)
    return pd.DataFrame(picked).reset_index(drop=True)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", type=Path, default=ROOT / "configs/preprocess.yaml")
    ap.add_argument("--subset", default="pilot", help="'full' or a name under subsets: in the config")
    ap.add_argument("--stages", nargs="+", default=["all"], choices=STAGES + ["all"])
    args = ap.parse_args()
    stages = STAGES if "all" in args.stages else args.stages

    cfg = yaml.safe_load(args.config.read_text(encoding="utf-8"))
    P = {k: ROOT / v for k, v in cfg["paths"].items()}
    work = P["interim"] / args.subset
    corpus, align_out, dict_path = work / "mfa_corpus", work / "alignments", P["interim"] / "mfa_dictionary.dict"
    meta_path = work / "metadata.csv"
    spans = json.loads(P["phrase_spans"].read_text(encoding="utf-8"))

    if "corpus" in stages:
        df = load_fsc(P["fsc_root"], P["mase_root"])
        missing = set(df.norm) - set(spans)
        if missing:
            sys.exit(f"phrases without annotation: {sorted(missing)[:5]} ...")
        sub = select_subset(df, args.subset, cfg, spans)
        work.mkdir(parents=True, exist_ok=True)
        sub.to_csv(meta_path, index=False)
        mfa.build_corpus(sub, P["fsc_root"], corpus)
        print(f"[corpus] {len(sub)} recordings, {sub.speaker_id.nunique()} speakers, "
              f"{sub.norm.nunique()} phrases -> {corpus}")

    if "dict" in stages:
        mfa.merge_dictionary(cfg["mfa"]["dictionary"], P["custom_dict"], dict_path)
        print(f"[dict] merged dictionary -> {dict_path}")

    if "align" in stages:
        m = cfg["mfa"]
        t0 = time.time()
        common = ["-j", str(m["num_jobs"]), "--clean", "--overwrite", "-q",
                  "-t", str(work / "mfa_tmp")]
        mfa.run(["validate", str(corpus), str(dict_path), "--acoustic_model_path",
                 m["acoustic_model"], "--ignore_acoustics", *common], work / "logs/validate.log")
        mfa.run(["align", str(corpus), str(dict_path), m["acoustic_model"], str(align_out),
                 "--output_format", "json", "--beam", str(m["beam"]), "--retry_beam",
                 str(m["retry_beam"]), *common], work / "logs/align.log")
        (work / "timing.json").write_text(json.dumps({"align_seconds": round(time.time() - t0, 1)}))
        print(f"[align] done in {time.time() - t0:.0f}s -> {align_out}")

    if "build" in stages or "qc" in stages:
        meta = pd.read_csv(meta_path)
        out_jsonl = P["processed"] / f"fsc_aaft_{args.subset}.jsonl"
        if "build" in stages:
            build_manifest(meta, spans, align_out, P["fsc_root"], out_jsonl, cfg["qc"])
        if "qc" in stages:
            run_qc(out_jsonl, P["reports"] / "qc" / args.subset, work, P["fsc_root"], cfg["qc"])


if __name__ == "__main__":
    main()
