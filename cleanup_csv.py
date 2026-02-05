#!/usr/bin/env python3
import csv
import sys
import os

def process_csv(input_file):
    if not os.path.exists(input_file):
        print(f"Error: File '{input_file}' not found.")
        sys.exit(1)

    try:
        with open(input_file, mode='r', newline='', encoding='utf-8') as f:
            reader = list(csv.DictReader(f))
            
            if not reader:
                print("Error: CSV is empty or has no data rows.")
                return

            # Find the most recent date
            recent_date = max(row['Date'] for row in reader)
            
            # Get the fieldnames from the first row of the DictReader
            fieldnames = reader[0].keys()
            
            # Print filtered rows to stdout
            writer = csv.DictWriter(sys.stdout, fieldnames=fieldnames)
            writer.writeheader()
            for row in reader:
                if row['Date'] == recent_date:
                    writer.writerow(row)

    except Exception as e:
        print(f"An error occurred: {e}")
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 cleanup_csv.py <input_csv_file>")
        sys.exit(1)
        
    process_csv(sys.argv[1])
