"""Author: Vasiliy Zdanovskiy <vasilyvz@gmail.com>"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import pandas as pd

REQUIRED_COLUMNS = ("t", "data", "error", "model", "pull")


@dataclass(slots=True)
class CniDataset:
    name: str
    frame: pd.DataFrame

    @property
    def t(self):
        return self.frame["t"].to_numpy()

    @property
    def data(self):
        return self.frame["data"].to_numpy()

    @property
    def error(self):
        return self.frame["error"].to_numpy()

    @property
    def model(self):
        return self.frame["model"].to_numpy()


def load_dataset(path: str | Path, name: str | None = None) -> CniDataset:
    path = Path(path)
    frame = pd.read_csv(path)
    missing = [c for c in REQUIRED_COLUMNS if c not in frame.columns]
    if missing:
        raise ValueError(f"Missing required columns in {path}: {missing}")
    frame = frame.sort_values("t").reset_index(drop=True)
    if name is None:
        name = path.stem
    return CniDataset(name=name, frame=frame)
