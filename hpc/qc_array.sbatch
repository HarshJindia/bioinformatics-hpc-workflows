#!/usr/bin/env bash
#SBATCH --job-name=numeric-qc
#SBATCH --cpus-per-task=1
#SBATCH --mem=1G
#SBATCH --time=00:05:00
#SBATCH --output=qc-%A_%a.log
set -euo pipefail
[[ $# -eq 2 ]] || { echo 'Usage: sbatch --array=0-N hpc/qc_array.sbatch manifest.csv output_dir' >&2; exit 2; }
cd "${SLURM_SUBMIT_DIR:?Submit from repository root}"
python batch_summary.py --manifest "$1" --out "$2" --index "${SLURM_ARRAY_TASK_ID:?Array index missing}"
