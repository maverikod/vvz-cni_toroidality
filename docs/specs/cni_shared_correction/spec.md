# Spec — shared CNI correction test

## Goal
Discriminate between a minimal polynomial correction and a minimal interference correction under a shared-form constraint across 7 TeV and 13 TeV.

## Input
Two CSV files with the schema:
`t`, `data`, `error`, `model`, `pull`.

## Shared-form rule
Shape parameters are shared across both energies.
Only amplitude parameters may vary per dataset if the model class requires it.

## Ranking criteria
1. Remove the sign-flip residual.
2. Keep one shared form across both energies.
3. Minimize weighted chi-square.
4. Minimize residual edge asymmetry.
