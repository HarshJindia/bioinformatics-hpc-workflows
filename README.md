# Reproducible bioinformatics HPC workflows

A portable SLURM job-array pattern for manifest-driven analysis. Each task validates its sample identifier, reads a separate numerical table and creates an independent JSON QC summary; no institutional paths or scheduler allocation information are hard-coded.

## Workflow

1. Prepare a manifest with `sample_id` and `input_csv`.
2. Validate that each ID is unique and all inputs exist.
3. Run locally to test the workflow or submit one job per manifest record.
4. Collect per-sample results and retain scheduler logs for traceability.

## Quick start (local)

Python 3.10+; standard library only.

```bash
git clone https://github.com/HarshJindia/bioinformatics-hpc-workflows.git
cd bioinformatics-hpc-workflows
python -m unittest discover -s tests -v
python batch_summary.py --manifest examples/manifest.csv --out results
```

Example JSON summaries are committed in `examples/output/`. Input files are small, entirely synthetic numerical tables.

## SLURM job array

```bash
sbatch --array=0-2 hpc/qc_array.sbatch examples/manifest.csv results
```

The example manifest has three rows; set the array range to match your own manifest. Add your cluster's required partition, account and environment configuration when submitting. The local Python demo and tests are verified; the SLURM script was syntax-checked, not submitted to a live cluster.

## Repo layout

- `batch_summary.py`: manifest validation and per-file numeric QC
- `hpc/qc_array.sbatch`: portable array job template
- `examples/`: synthetic inputs, manifest and expected outputs
- `tests/`: checks for invalid manifests and independent task outputs

The workflow is a reusable example of HPC organization, not a clinical analysis pipeline. No unpublished research data or internal infrastructure details are included.

## Development history

The underlying research workflow predates this public repository. Related original analysis scripts in the HPC source archive have recorded last-modified dates of **November 20, 2026**. The portable implementation, synthetic demonstration and documentation were prepared for public release on **December 2, 2026**. Git commits record the portfolio publication and refactoring rather than the dates of the original research. Archive timestamps indicate recorded source-file modification dates, not a complete version history.
