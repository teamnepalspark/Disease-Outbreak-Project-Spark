import pandas as pd
import warnings

warnings.filterwarnings('ignore')


# Function 1: Load and clean the outbreak data from a CSV file
def load_outbreak_data(filepath):
    df = pd.read_csv(filepath, parse_dates=['date'])

    # Fill in any missing case/death/recovery numbers with 0
    for col in ['cases', 'deaths', 'recoveries']:
        missing = df[col].isnull().sum()
        if missing:
            df[col] = df[col].fillna(0)
            print(f"Fixed {missing} missing value(s) in '{col}' - filled with 0")

    # Fill missing population values with the average
    missing_pop = df['population_million'].isnull().sum()
    if missing_pop:
        df['population_million'] = df['population_million'].fillna(
            df['population_million'].median()
        )
        print(f"Fixed {missing_pop} missing value(s) in 'population_million' - filled with median")

    # Make sure case numbers are whole numbers
    df['cases'] = df['cases'].astype(int)
    df['deaths'] = df['deaths'].astype(int)
    df['recoveries'] = df['recoveries'].astype(int)

    # Sort by country and then by date
    df.sort_values(['country', 'date'], inplace=True)
    df.reset_index(drop=True, inplace=True)

    print(f"\nLoaded {len(df)} records from {df['country'].nunique()} countries "
          f"covering {df['disease'].nunique()} diseases")
    print(f"Time period: {df['date'].min().strftime('%B %Y')} to {df['date'].max().strftime('%B %Y')}")

    return df


# Function 2: Detect months where cases spiked unusually high
def detect_surge(df, window=2, multiplier=1.5):
    surge_rows = []

    for (country, disease), group in df.groupby(['country', 'disease']):
        group = group.sort_values('date').copy()

        # Calculate the average of the previous months
        group['rolling_mean'] = group['cases'].shift(1).rolling(window=window).mean()
        group['surge_factor'] = group['cases'] / group['rolling_mean']

        # Flag any month where cases jumped well above the recent average
        surges = group[group['surge_factor'] >= multiplier].copy()
        surge_rows.append(surges)

    if not surge_rows:
        return pd.DataFrame()

    result = pd.concat(surge_rows, ignore_index=True)
    return result[['country', 'disease', 'date', 'cases', 'surge_factor']]


# Function 3: Print alerts for countries with high cases or high death rates
def generate_alert(df, case_threshold=150, mortality_threshold=7.0):
    alerts = []

    for _, row in df.iterrows():
        mortality = round((row['deaths'] / row['cases']) * 100, 2) if row['cases'] > 0 else 0.0

        if row['cases'] >= case_threshold:
            alerts.append(
                f"{row['country']} had {row['cases']} {row['disease']} cases in "
                f"{row['date'].strftime('%B %Y')} - above the {case_threshold} case limit"
            )

        if mortality >= mortality_threshold:
            alerts.append(
                f"{row['country']} had a {mortality}% death rate for {row['disease']} in "
                f"{row['date'].strftime('%B %Y')} - above the {mortality_threshold}% limit"
            )

    print(f"\n{len(alerts)} alert(s) found across the dataset\n")
    for alert in alerts:
        print(f"  WARNING: {alert}")

    return alerts


# Function 4: Print a plain summary report of the whole dataset
def generate_report(df):
    print("\n" + "-" * 50)
    print("        DISEASE OUTBREAK SUMMARY REPORT")
    print("-" * 50)

    total_cases = df['cases'].sum()
    total_deaths = df['deaths'].sum()
    total_recoveries = df['recoveries'].sum()
    overall_mortality = round((total_deaths / total_cases) * 100, 2) if total_cases > 0 else 0.0

    print(f"\nTotal cases recorded   : {total_cases:,}")
    print(f"Total deaths           : {total_deaths:,}")
    print(f"Total recoveries       : {total_recoveries:,}")
    print(f"Overall mortality rate : {overall_mortality}%")

    print("\nBreakdown by disease:")
    disease_summary = df.groupby('disease')[['cases', 'deaths', 'recoveries']].sum()
    for disease, row in disease_summary.iterrows():
        m_rate = round((row['deaths'] / row['cases']) * 100, 2) if row['cases'] > 0 else 0.0
        r_rate = round((row['recoveries'] / row['cases']) * 100, 2) if row['cases'] > 0 else 0.0
        print(f"  {disease}: {row['cases']:,} cases, {m_rate}% mortality, {r_rate}% recovery")

    print("\nTop 3 most affected countries:")
    top3 = df.groupby('country')['cases'].sum().sort_values(ascending=False).head(3)
    for rank, (country, cases) in enumerate(top3.items(), start=1):
        print(f"  {rank}. {country} with {cases:,} total cases")

    print("\n" + "-" * 50)
