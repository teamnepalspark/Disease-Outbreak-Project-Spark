# ================================================================
#  STANDALONE FUNCTION 1: load_outbreak_data
# ================================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import matplotlib.gridspec as gridspec
import seaborn as sns
import warnings

warnings.filterwarnings('ignore')

def load_outbreak_data(filepath):
    """
    Load the outbreak CSV into a cleaned pandas DataFrame.
    Steps:
      - Parse date column
      - Fill any missing numeric values (0 for counts, median for population)
      - Enforce integer types for count columns
      - Sort by country then date
    Returns: pd.DataFrame
    """
    df = pd.read_csv(filepath, parse_dates=['date'])

    # -- handle missing values --
    for col in ['cases', 'deaths', 'recoveries']:
        n = df[col].isnull().sum()
        if n:
            df[col] = df[col].fillna(0)
            print(f"  [cleaned] {n} missing value(s) in '{col}' -> filled with 0")

    n_pop = df['population_million'].isnull().sum()
    if n_pop:
        df['population_million'] = df['population_million'].fillna(
            df['population_million'].median()
        )
        print(f"  [cleaned] {n_pop} missing value(s) in 'population_million' -> filled with median")

    # -- enforce types --
    df['cases']      = df['cases'].astype(int)
    df['deaths']     = df['deaths'].astype(int)
    df['recoveries'] = df['recoveries'].astype(int)

    df.sort_values(['country', 'date'], inplace=True)
    df.reset_index(drop=True, inplace=True)

    print(f"\n[OK] {len(df)} records loaded | "
          f"{df['country'].nunique()} countries | "
          f"{df['disease'].nunique()} diseases")
    print(f"[OK] Period : {df['date'].min().strftime('%b %Y')} -> "
          f"{df['date'].max().strftime('%b %Y')}")

    return df