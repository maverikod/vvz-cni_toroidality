# cni_toroidality

Flat-layout Python project for testing shared CNI correction families on 7 TeV and 13 TeV proton datasets.

## What it does
- loads exported CNI CSV files with columns `t`, `data`, `error`, `model`, `pull`
- normalizes the CNI window to `tau`
- fits four correction families:
  - `p2`: `a1*tau + a3*tau^3`
  - `s1`: `k*tanh(lambda*tau)`
  - `i2`: `k1*tau*exp(-alpha1*tau^2) + k2*tau*exp(-alpha2*tau^2)`
  - `i1`: `k1*exp(-alpha1*tau^2) + k2*exp(-alpha2*tau^2)`
- compares fit quality under a **shared-form** constraint across both energies
- writes machine-readable outputs and plots

## Install
```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
```

## CLI
```bash
cni-toroidality fit   --csv7 path/to/cni_7TeV.csv   --csv13 path/to/cni_13TeV.csv   --outdir results
```

## Output
- `summary.json`
- `fit_table.csv`
- `corrected_7TeV.csv`
- `corrected_13TeV.csv`
- `comparison.png`

## Input schema
Required columns:
- `t`
- `data`
- `error`
- `model`
- `pull`
