"""Author: Vasiliy Zdanovskiy <vasilyvz@gmail.com>"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


def plot_corrected_tables(csv7: str | Path, csv13: str | Path, outpath: str | Path) -> None:
    df7 = pd.read_csv(csv7)
    df13 = pd.read_csv(csv13)

    fig, axes = plt.subplots(2, 1, figsize=(8, 8), sharex=False)
    for ax, df, title in [(axes[0], df7, '7 TeV'), (axes[1], df13, '13 TeV')]:
        ax.plot(df['t'], df['pull'], label='original pull')
        ax.plot(df['t'], df['corrected_pull'], label='corrected pull')
        ax.axhline(0.0, color='black', linewidth=0.8)
        ax.set_title(title)
        ax.set_xlabel('t')
        ax.set_ylabel('pull')
        ax.legend()
    fig.tight_layout()
    plt.savefig(outpath, dpi=150)
    plt.close(fig)
