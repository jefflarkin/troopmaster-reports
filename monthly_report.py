#!/usr/bin/env python3
"""
Parse a PDF report and extract all requirements completed within a particular month and year.
Outputs a markdown table with the total number of requirements completed.
"""

import argparse
import pandas as pd
from tm_requirements import get_requirements_by_month_year


def main():
    parser = argparse.ArgumentParser(
        description='Parse PDF report and extract requirements completed in a specific month and year'
    )
    parser.add_argument('pdf_file', help='Path to the PDF report file')
    parser.add_argument('--month', type=int, required=True, 
                       choices=range(1, 13), 
                       help='Month (1-12)')
    parser.add_argument('--year', type=int, required=True,
                       help='Year (e.g., 2025)')
    parser.add_argument('--debug', action='store_true',
                       help='Enable debug output')
    
    args = parser.parse_args()
    
    # Extract requirements as DataFrame
    df = get_requirements_by_month_year(args.pdf_file, args.month, args.year, debug=args.debug)
    
    # Output markdown table using pandas built-in method
    if df.empty:
        print("No requirements found.")
    else:
        print(df.to_markdown(index=False))
    
    # Print total
    total = len(df)
    print(f"\n**Total requirements completed: {total}**")


if __name__ == '__main__':
    main()

