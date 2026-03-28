<!--
Author: Vasiliy Zdanovskiy
email: vasilyvz@gmail.com
-->

# Project overlay — cni_toroidality

## Functional context
This repository implements the first numeric discriminator for proton toroidality in the CNI window.
It fits and compares shared-form correction families against two datasets (7 TeV and 13 TeV) with the same schema:
`t`, `data`, `error`, `model`, `pull`.

## Repository paths
- Production package: `cni_toroidality/`
- Tests: `tests/`
- Technical spec: `docs/specs/cni_shared_correction/spec.md`
- CLI entrypoint: `cni-toroidality`

## Scope of the code
The code does **not** reconstruct ROOT/TOTEM data. It starts from exported CSV arrays and:
1. normalizes the CNI window to `tau`,
2. fits shared-form correction families,
3. compares polynomial vs interference hypotheses,
4. emits tables, JSON summaries, and plots.
