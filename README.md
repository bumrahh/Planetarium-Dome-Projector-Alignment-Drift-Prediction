# Planetarium Dome Projector Alignment Drift Prediction

This folder contains a complete Eris-style ML challenge draft:

- `raw/generate_raw.py` creates a deterministic synthetic raw dataset.
- `raw/data.csv` is the generated source dataset.
- `dataset_description_eris_upload.md` is the dataset description to paste when uploading `data.csv` at the top level.
- `prepare.py` builds public/private challenge splits with opaque IDs and leakage removal.
- `problem.md` is the challenge statement shown to solvers.
- `grade.py` validates submissions and computes the private score.
- `config.yaml` defines task metadata and score direction.
- `rubrics.yaml` contains task-specific rubric criteria.
- `reference_solution.py` and `solution.ipynb` are solvability checks.

## Submission Mapping

1. Create the dataset first.
   - Upload `raw/data.csv` as `data.csv`.
   - Paste `dataset_description_eris_upload.md` into the dataset description.
   - Select `CC0 1.0 Public Domain`.

2. Create the challenge from that dataset.
   - Domain: `Tabular`
   - Difficulty: `Medium`
   - Title: `Planetarium Dome Projector Alignment Drift Prediction`
   - Paste `problem.md` as the problem description.
   - Set grade direction to `Minimize`, min score `0`, max score `999`.
   - Paste `grade.py` as the grading script.
   - Paste `prepare.py` as the preparation script, then run prepare.
   - Add the criteria from `rubrics.yaml`.

3. Submit the reference solution.
   - Upload `solution.ipynb`.
   - It reads from `/dataset/public`, writes `/working/submission.csv`, and uses only pandas/numpy.

