import pandas as pd


class Country:
    def __init__(self, name, population):
        self.name = name
        self.population = population
        self._df = pd.DataFrame()

    def set_data(self, df):
        self._df = df

    def get_stats(self):
        """Returns a summary for reports and alerts."""
        total_c = self._df['cases'].sum()
        total_d = self._df['deaths'].sum()
        total_r = self._df['recoveries'].sum()

        return {
            "total_cases": total_c,
            "total_deaths": total_d,
            "total_recoveries": total_r,
            "active_cases": total_c - (total_d + total_r),
            "mortality_rate": (total_d / total_c) if total_c > 0 else 0
        }

    def get_trend_data(self):
        """Provides (dates, cases)."""
        return self._df['date'], self._df['cases']

    def __repr__(self):
        return f"<Country: {self.name}>"


class OutbreakTracker:
    def __init__(self):
        self.countries = {}

    def populate_from_dataframe(self, df):
        for name, group in df.groupby('country'):
            latest_pop = group['population_million'].iloc[-1]

            c_obj = Country(name, latest_pop)
            c_obj.set_data(group)
            self.countries[name] = c_obj

    def get_comparison_df(self):
        """
        Builds a summary table of all countries.
        """
        summary = []
        for name, country in self.countries.items():
            stats = country.get_stats()
            summary.append({
                "country": name,
                "population": country.population,
                "total_cases": stats["total_cases"],
                "active_cases": stats["active_cases"],
            })
        return pd.DataFrame(summary)

    def get_country(self, name):
        return self.countries.get(name)
