import re

import numpy as np
import pandas as pd


class DataCleaning:
    def _normalize_nulls(self, df):
        return df.replace(
            to_replace=r"(?i)^\s*(?:null|none|n/?a|nan)?\s*$",
            value=np.nan,
            regex=True,
        )

    def clean_user_data(self, df):
        df = self._normalize_nulls(df)
        df = self.clean_invalid_date(df, "date_of_birth")
        df = self.clean_invalid_date(df, "join_date")
        return df.drop(columns=["1", "index"], errors="ignore")

    def clean_order_data(self, df):
        df = self._normalize_nulls(df)
        df = df.drop(
            columns=["1", "first_name", "last_name", "level_0", "index"],
            errors="ignore",
        )
        if "card_number" not in df.columns:
            raise KeyError("Required column not found: card_number")

        valid_cards = df["card_number"].astype("string").str.fullmatch(r"\d+")
        df = df.loc[valid_cards.fillna(False)].copy()
        return df.dropna(how="any")

    def clean_store_data(self, df):
        df = self._normalize_nulls(df)
        df = df.drop(columns=["lat", "index"], errors="ignore")
        df = self.clean_invalid_date(df, "opening_date")
        if "staff_numbers" not in df.columns:
            raise KeyError("Required column not found: staff_numbers")

        staff_numbers = df["staff_numbers"].map(self.remove_char_from_string)
        df["staff_numbers"] = pd.to_numeric(
            staff_numbers, errors="coerce", downcast="integer"
        )
        return df.dropna(subset=["staff_numbers"])

    def remove_char_from_string(self, value):
        return re.sub(r"\D", "", str(value))

    def clean_invalid_date(self, df, column_name):
        if column_name not in df.columns:
            raise KeyError("Required column not found: {}".format(column_name))

        raw_dates = df[column_name]
        parsed_dates = pd.to_datetime(raw_dates, format="%Y-%m-%d", errors="coerce")
        for date_format in ("%Y %B %d", "%B %Y %d"):
            parsed_dates = parsed_dates.fillna(
                pd.to_datetime(raw_dates, format=date_format, errors="coerce")
            )
        parsed_dates = parsed_dates.fillna(pd.to_datetime(raw_dates, errors="coerce"))
        df[column_name] = parsed_dates
        return df.dropna(subset=[column_name])
