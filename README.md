# Assets & Liabilities CSV Processor

A simple and reliable Python script to process daily balance CSV files. It extracts only the records corresponding to the most recent date found in the dataset.

## Features
- Automatically detects the latest date in the `Date` column (YYYY-MM-DD).
- Preserves the original CSV header.
- Filters and outputs only the most recent rows to standard output.
- Simple, zero-dependency Python script.

## Usage

### Prerequisites
- Python 3.x

### Running the Script

You can run the script by passing the input CSV file as an argument:

```bash
python3 cleanup_csv.py your_data.csv
```

To save the output to a new file:

```bash
python3 cleanup_csv.py your_data.csv > cleaned_data.csv
```

### Data Format
The script expects a CSV with at least a `Date` column in `YYYY-MM-DD` format. Example:

```csv
Date,Balance,Account
2026-02-01,1000.00,Savings
2026-02-02,1100.00,Savings
```

## Files
- `cleanup_csv.py`: The processing script.
- `sample_data.csv`: Example data used for testing.
