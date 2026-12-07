# Multinational Retail Data Centralization

This repository contains a local CSV cleaning pipeline for the retail data
files checked into the project. It cleans legacy users, store details, and
orders data, and writes the results as CSV files.

## Run locally

1. Install Python 3.12.
2. (Optional) Create and activate a virtual environment.
3. Install dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

4. Run the pipeline from the repository root:

   ```powershell
   python main.py
   ```

The default input files are `legacy_users.csv`, `legacy_store_details.csv`,
and `orders_table.csv` in the repository root. Cleaned files are written to
`outputs/`. You can choose other directories:

```powershell
python main.py --input-dir path\to\csv-files --output-dir path\to\output
```

## GitHub Actions

The workflow in `.github/workflows/ci.yml` runs the tests and cleaning pipeline
on pushes, pull requests, or manual dispatch. The cleaned CSVs are published
as the `cleaned-retail-data` workflow artifact; generated files are not
committed to the repository.

## Visual Studio Code

Open the repository folder in Visual Studio Code. The workspace recommends
the Python and Pylance extensions. Select your Python interpreter, then use
the integrated terminal to install dependencies and run the commands above.

## Data scope

The automated pipeline uses the three local CSV inputs listed above. It does
not connect to a database or fetch data from external services. Card details,
products, and date-time data are not included in this local pipeline because
their source files are not present in the repository.

## License

MIT License
