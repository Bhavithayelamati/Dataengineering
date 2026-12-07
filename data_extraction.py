from pathlib import Path

import pandas as pd


class DataExtractor:
    def read_csv(self, path, **options):
        return pd.read_csv(Path(path), **options)
