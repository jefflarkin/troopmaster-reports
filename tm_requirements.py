#!/usr/bin/env python3
"""
Reusable module for parsing requirements from PDF reports using tm_parser.

This module provides functions to extract rank requirements from PDF reports
and return them as pandas DataFrames for easy manipulation and analysis.
"""

from datetime import datetime, date
import pandas as pd
from tm_parser import Parser


def parse_date(date_val):
    """
    Parse a date value that could be a string, date object, or datetime object.
    
    Args:
        date_val: A date string, date object, or datetime object
        
    Returns:
        datetime object if parsing succeeds, None otherwise
    """
    # If it's already a date or datetime object, use it directly
    if isinstance(date_val, date):
        return datetime.combine(date_val, datetime.min.time())
    if isinstance(date_val, datetime):
        return date_val
    
    # If it's a string, try to parse it
    if isinstance(date_val, str):
        # Try different date formats
        formats = ['%Y-%m-%d', '%m/%d/%y', '%m/%d/%Y', '%Y-%m-%d %H:%M:%S']
        for fmt in formats:
            try:
                return datetime.strptime(date_val, fmt)
            except ValueError:
                continue
    
    return None


def get_all_requirements(pdf_path, debug=False):
    """
    Extract all rank requirements from a PDF report.
    
    Args:
        pdf_path: Path to the PDF report file
        debug: If True, print debug information
        
    Returns:
        pandas.DataFrame: DataFrame with columns: Scout, Rank, Requirement, Date, Type
    """
    parser = Parser(infile=pdf_path)
    completed_requirements = []
    
    for scout in parser:
        scout_name = scout[1]['Data']['Name']
        
        # Check rank requirements
        if 'Advancement' in scout[1] and 'Ranks' in scout[1]['Advancement']:
            for rank_name, rank_data in scout[1]['Advancement']['Ranks'].items():
                if 'Requirements' in rank_data:
                    for req_id, req_data in rank_data['Requirements'].items():
                        # Skip if req_data is not a dict or is empty
                        if not isinstance(req_data, dict) or not req_data:
                            continue
                        
                        if 'Date' in req_data:
                            date_val = req_data['Date']
                            
                            if debug:
                                print(f"DEBUG: {scout_name} - {rank_name} - {req_id}: date_val={date_val}, type={type(date_val)}")
                            
                            # Skip if date is None, empty string, or empty
                            if date_val is None or (isinstance(date_val, str) and not date_val.strip()):
                                continue
                            
                            date_obj = parse_date(date_val)
                            
                            if debug and date_obj:
                                print(f"DEBUG: Parsed to {date_obj}, year={date_obj.year}, month={date_obj.month}")
                            
                            if date_obj:
                                # Format date string consistently
                                formatted_date = date_obj.strftime('%Y-%m-%d')
                                completed_requirements.append({
                                    'Scout': scout_name,
                                    'Rank': rank_name,
                                    'Requirement': str(req_id),
                                    'Date': formatted_date,
                                    'Type': 'Rank Requirement'
                                })
    
    # Create DataFrame
    if completed_requirements:
        df = pd.DataFrame(completed_requirements)
        # Sort by date, then by rank, then by requirement
        df = df.sort_values(by=['Date', 'Rank', 'Requirement']).reset_index(drop=True)
    else:
        # Return empty DataFrame with correct columns
        df = pd.DataFrame(columns=['Scout', 'Rank', 'Requirement', 'Date', 'Type'])
    
    return df


def get_requirements_by_month_year(pdf_path, month, year, debug=False):
    """
    Extract all requirements completed in the specified month and year.
    
    Args:
        pdf_path: Path to the PDF report file
        month: Month (1-12)
        year: Year (e.g., 2025)
        debug: If True, print debug information
        
    Returns:
        pandas.DataFrame: DataFrame with columns: Scout, Rank, Requirement, Date, Type
    """
    # Get all requirements first
    df = get_all_requirements(pdf_path, debug=debug)
    
    if df.empty:
        return df
    
    # Filter by month and year
    if debug:
        print(f"DEBUG: Filtering for {year}-{month:02d}")
    
    # Work with a copy to avoid modifying the original
    df_copy = df.copy()
    
    # Convert Date column to datetime for filtering
    df_copy['Date'] = pd.to_datetime(df_copy['Date'])
    
    # Filter by year and month
    filtered_df = df_copy[(df_copy['Date'].dt.year == year) & (df_copy['Date'].dt.month == month)]
    
    # Convert Date back to string format
    filtered_df = filtered_df.copy()
    filtered_df['Date'] = filtered_df['Date'].dt.strftime('%Y-%m-%d')
    
    return filtered_df.reset_index(drop=True)

