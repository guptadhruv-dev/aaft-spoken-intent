#!/bin/bash
#SBATCH --job-name=aaft
#SBATCH --partition=h100-single
#SBATCH --gres=gpu:h100:1
#SBATCH --cpus-per-task=16
#SBATCH --mem=64G
#SBATCH --time=14:00:00
#SBATCH --output=logs/%x-%j.out

set -euo pipefail

module load python/3.12.4 ffmpeg/7.1.1
source "$HOME/aaft-venv/bin/activate"
export HF_HUB_VERBOSITY=error HF_HUB_DISABLE_PROGRESS_BARS=1

cd "$SLURM_SUBMIT_DIR"
mkdir -p outputs/notebooks
nvidia-smi --query-gpu=name,memory.total,driver_version --format=csv

papermill experiments.ipynb outputs/notebooks/experiments_executed.ipynb -k aaft --start-timeout 600 --log-output
