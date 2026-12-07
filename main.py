import argparse
from pathlib import Path

from data_cleaning import DataCleaning
from data_extraction import DataExtractor


INPUT_FILES = {
    "legacy_users.csv": ("dim_users.csv", "clean_user_data"),
    "legacy_store_details.csv": ("dim_store_details.csv", "clean_store_data"),
    "orders_table.csv": ("orders_table.csv", "clean_order_data"),
}


def run_pipeline(input_dir, output_dir):
    input_dir = Path(input_dir)
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    extractor = DataExtractor()
    cleaning = DataCleaning()
    results = {}

    for input_name, (output_name, cleaning_method) in INPUT_FILES.items():
        input_path = input_dir / input_name
        if not input_path.is_file():
            raise FileNotFoundError("Required input file not found: {}".format(input_path))

        read_options = {}
        if input_name == "orders_table.csv":
            read_options["dtype"] = {"card_number": "string"}
        frame = extractor.read_csv(input_path, **read_options)
        cleaned = getattr(cleaning, cleaning_method)(frame)
        output_path = output_dir / output_name
        cleaned.to_csv(output_path, index=False)
        results[output_name] = len(cleaned)
        print("Wrote {} rows to {}".format(len(cleaned), output_path))

    return results


def main():
    project_dir = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description="Clean the local retail CSV datasets.")
    parser.add_argument(
        "--input-dir",
        type=Path,
        default=project_dir,
        help="Directory containing the three source CSV files.",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=project_dir / "outputs",
        help="Directory where cleaned CSV files will be written.",
    )
    args = parser.parse_args()
    run_pipeline(args.input_dir, args.output_dir)


if __name__ == "__main__":
    main()
