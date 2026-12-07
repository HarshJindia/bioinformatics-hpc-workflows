# Reproducible bioinformatics HPC workflows

This is an example of how to organize an HPC analysis with a SLURM job array. Each job reads one sample from a manifest, checks the input and writes its own QC summary as JSON. The paths and scheduler settings can be changed for a different computing environment.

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

The included tables are simulated so the workflow can be tested without research data. Internal infrastructure details are not included.

## Source notes

This example was adapted from earlier HPC workflows and uses public or simulated inputs. The [source history](historical-source/README.md) records the original file timestamps; Git commits record the public release.
