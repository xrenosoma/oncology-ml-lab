"""Dataset loading, validation, and train-test splitting."""

from pathlib import Path

import pandas as pd

FEATURES = [
    "radius",
    "texture",
    "perimeter",
    "area",
    "smoothness",
    "compactness",
    "concavity",
    "concave_points",
    "symmetry",
    "fractal_dimension",
]

STATISTICS = ["mean", "se", "worst"]


def load_dataset(data_path: Path) -> pd.DataFrame:
    """Load the WDBC dataset with descriptive column names."""

    column_names = ["id", "diagnosis"]

    for statistic in STATISTICS:
        for feature in FEATURES:
            column_names.append(f"{feature}_{statistic}")

    return pd.read_csv(
        data_path,
        header=None,
        names=column_names,
    )
