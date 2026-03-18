
import matplotlib.pyplot as plt
import pandas as pd

# ---------------------------------------
# Visualization Functions
# ---------------------------------------

def line_chart(df):
    """
    Line Chart: Cases over time
    """

    plt.figure()

    for country in df["country"].unique():

        country_data = df[df["country"] == country]

        plt.plot(
            country_data["date"],
            country_data["cases"],
            label=country
        )

    plt.title("Disease Cases Over Time")
    plt.xlabel("Date")
    plt.ylabel("Cases")
    plt.legend()

    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.show()


def bar_chart(tracker):
    """
    Bar Chart: Country comparison
    """

    totals = tracker.get_country_totals()

    countries = list(totals.keys())
    cases = list(totals.values())

    plt.figure()

    plt.bar(countries, cases)

    plt.title("Total Cases by Country")
    plt.xlabel("Country")
    plt.ylabel("Total Cases")

    plt.show()


def scatter_plot(df):
    """
    Scatter Plot: Cases vs Population
    """

    plt.figure()

    plt.scatter(df["population"], df["cases"])

    plt.title("Cases vs Population")
    plt.xlabel("Population")
    plt.ylabel("Cases")

    plt.show()

