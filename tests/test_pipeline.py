import tempfile
import unittest
from pathlib import Path

import pandas as pd

from main import run_pipeline


class PipelineTests(unittest.TestCase):
    def test_pipeline_cleans_local_csv_files_and_writes_outputs(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            input_dir = root / "input"
            output_dir = root / "output"
            input_dir.mkdir()

            pd.DataFrame(
                {
                    "index": [0, 1],
                    "user_uuid": ["valid-user", "invalid-user"],
                    "date_of_birth": ["1990-01-02", "not-a-date"],
                    "join_date": ["2020-03-04", "2020-03-04"],
                }
            ).to_csv(input_dir / "legacy_users.csv", index=False)
            pd.DataFrame(
                {
                    "index": [0, 1],
                    "lat": [1.0, 2.0],
                    "store_code": ["store-1", "store-2"],
                    "staff_numbers": ["12 staff", "unknown"],
                    "opening_date": ["2015-06-07", "2016-06-07"],
                }
            ).to_csv(input_dir / "legacy_store_details.csv", index=False)
            pd.DataFrame(
                {
                    "level_0": [0, 1],
                    "index": [0, 1],
                    "first_name": ["A", "B"],
                    "last_name": ["One", "Two"],
                    "card_number": ["0012345678901234", "12345?"],
                    "product_quantity": [2, 1],
                }
            ).to_csv(input_dir / "orders_table.csv", index=False)

            row_counts = run_pipeline(input_dir, output_dir)

            self.assertEqual(
                row_counts,
                {
                    "dim_users.csv": 1,
                    "dim_store_details.csv": 1,
                    "orders_table.csv": 1,
                },
            )
            self.assertTrue((output_dir / "dim_users.csv").is_file())
            self.assertTrue((output_dir / "dim_store_details.csv").is_file())
            self.assertTrue((output_dir / "orders_table.csv").is_file())

            cleaned_stores = pd.read_csv(output_dir / "dim_store_details.csv")
            self.assertEqual(cleaned_stores.loc[0, "staff_numbers"], 12)
            self.assertNotIn("lat", cleaned_stores.columns)

            cleaned_orders = pd.read_csv(
                output_dir / "orders_table.csv", dtype={"card_number": "string"}
            )
            self.assertEqual(
                cleaned_orders.loc[0, "card_number"], "0012345678901234"
            )
            self.assertNotIn("first_name", cleaned_orders.columns)


if __name__ == "__main__":
    unittest.main()
