"""Author: Vasiliy Zdanovskiy <vasilyvz@gmail.com>"""

from __future__ import annotations

import argparse
from pathlib import Path

from .api import fit_shared_corrections
from .plotting import plot_corrected_tables


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog='cni-toroidality')
    sub = parser.add_subparsers(dest='command', required=True)

    fit = sub.add_parser('fit', help='Fit shared correction families to 7 TeV and 13 TeV CNI CSV files')
    fit.add_argument('--csv7', required=True)
    fit.add_argument('--csv13', required=True)
    fit.add_argument('--outdir', required=True)
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    if args.command == 'fit':
        summary = fit_shared_corrections(args.csv7, args.csv13, args.outdir)
        outdir = Path(args.outdir)
        plot_corrected_tables(outdir / 'corrected_7TeV.csv', outdir / 'corrected_13TeV.csv', outdir / 'comparison.png')
        print(f"Best model: {summary['best_model']['model_name']}")
        return 0
    parser.error('Unknown command')
    return 2


if __name__ == '__main__':
    raise SystemExit(main())
