#!/usr/bin/env python3
"""
CANSLIM Stock Screener - Automated Runner

Run this script to execute all notebooks in sequence and generate
a fresh watchlist based on William O'Neil's methodology.

Usage:
    python run_canslim_screen.py [--full-universe]
    
Options:
    --full-universe    Screen all S&P 500 + NASDAQ 100 stocks (slow)
                       Default is a sample of ~20 growth stocks
"""

import subprocess
import sys
import os
from datetime import datetime

def run_notebook(notebook_path):
    """Execute a Jupyter notebook and convert to script output."""
    print(f"\n{'='*60}")
    print(f"Running: {notebook_path}")
    print('='*60)
    
    try:
        # Use nbconvert to execute the notebook
        result = subprocess.run([
            sys.executable, '-m', 'jupyter', 'nbconvert',
            '--to', 'notebook',
            '--execute',
            '--inplace',
            '--ExecutePreprocessor.timeout=600',
            notebook_path
        ], capture_output=True, text=True)
        
        if result.returncode != 0:
            print(f"Error executing {notebook_path}:")
            print(result.stderr)
            return False
        
        print(f"✅ Completed: {notebook_path}")
        return True
        
    except Exception as e:
        print(f"Error: {e}")
        return False

def main():
    """Run all CANSLIM notebooks in sequence."""
    start_time = datetime.now()
    
    print("="*60)
    print("CANSLIM STOCK SCREENER")
    print(f"Started: {start_time.strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*60)
    
    notebooks = [
        '01_canslim_data_setup.ipynb',
        '02_canslim_screening.ipynb',
        '03_chart_analysis.ipynb',
        '04_market_direction.ipynb',
        '05_watchlist_generator.ipynb'
    ]
    
    # Change to notebook directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)
    
    success = True
    for notebook in notebooks:
        if not run_notebook(notebook):
            print(f"\n❌ Failed at: {notebook}")
            success = False
            break
    
    end_time = datetime.now()
    duration = end_time - start_time
    
    print("\n" + "="*60)
    if success:
        print("✅ CANSLIM SCREEN COMPLETE")
        print(f"\nOutput files:")
        print("  • canslim_final_watchlist.csv - Full watchlist")
        print("  • canslim_tier1_buys.csv - Ready to buy stocks")
        print("  • canslim_summary.txt - Summary report")
        print("  • market_analysis.json - Market conditions")
    else:
        print("❌ SCREEN FAILED - Check errors above")
    
    print(f"\nDuration: {duration}")
    print("="*60)

if __name__ == '__main__':
    main()
