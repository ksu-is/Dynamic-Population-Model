ethnic_data = {
    "United States": {
        2022: {
            "Non-Hispanic White": 58.9,
            "Hispanic": 19.1,
            "All remaining groups": 22.0
        },
        2060: {
            "Non-Hispanic White": 44.9,
            "Hispanic": 26.9,
            "All remaining groups": 28.2
        }
    },
    "United Kingdom": {
        2011: {
            "White": 86.0,
            "Asian": 7.5,
            "Other groups": 6.5
        },
        2021: {
            "White": 81.7,
            "Asian": 9.3,
            "Other groups": 9.0
        }
    }
}

ethnic_sources = {
    "United States": (
        "US Census Bureau, 2023 Population Projections. "
        "White refers to non-Hispanic White alone. "
        "2060 figures are projections."
    ),
    "United Kingdom": (
        "ONS Census 2011 and 2021. "
        "England and Wales only."
    )
}

ethnic_data.update({
    "Ireland": {
        2022: {
            "White Irish": 77.0,
            "Other or not stated": 23.0
        }
    },
    "Netherlands": {
        2024: {
            "Dutch origin": 72.0,
            "Foreign origin": 28.0
        }
    },
    "Norway": {
        2026: {
            "Other population": 78.3,
            "Immigrants": 17.5,
            "Born to immigrant parents": 4.2
        }
    },
    "Denmark": {
        2026: {
            "Danish origin": 83.2,
            "Immigrants and descendants": 16.8
        }
    }
})

ethnic_sources.update({
    "Ireland": "CSO Census 2022 - Ethnicity",
    "Netherlands": "CBS 2024 - Population by origin",
    "Norway": "Statistics Norway 2026 - Immigration background",
    "Denmark": "Statistics Denmark 2026 - Population by origin"
})

foreign_born = {
    "France": (2025, 14.0),
    "Germany": (2025, 20.5),
    "Spain": (2025, 19.3),
    "Belgium": (2025, 20.2),
    "Portugal": (2024, 16.0),
    "Switzerland": (2025, 31.7),
    "Hungary": (2025, 7.3),
    "Poland": (2025, 2.6),
    "Finland": (2025, 10.0),
    "Iceland": (2025, 21.8)
}

for name, (year, percentage) in foreign_born.items():
    ethnic_data[name] = {
        year: {
            "Native-born": round(100 - percentage, 2),
            "Foreign-born": percentage
        }
    }

    ethnic_sources[name] = (
        f"Eurostat {year} - Country of birth statistics"
    )

    ethnic_data.update({
    "China": {
        2010: {
            "Han": 91.51,
            "Ethnic minorities": 8.49
        },
        2020: {
            "Han": 91.11,
            "Ethnic minorities": 8.89
        }
    },
    "Singapore": {
        2026: {
            "Chinese": 73.9,
            "Malay": 13.5,
            "Indian": 9.0,
            "Other": 3.6
        }
    },
    "South Africa": {
        2022: {
            "Black African": 81.4,
            "Coloured": 8.2,
            "White": 7.3,
            "Indian or Asian": 2.7,
            "Other": 0.4
        }
    },
    "Australia": {
        2021: {
            "Foreign-born": 27.6,
            "Remaining population": 72.4
        }
    },
    "Canada": {
        2021: {
            "South Asian": 7.1,
            "Chinese": 4.7,
            "Black": 4.3,
            "Remaining population": 83.9
        }
    }
})

ethnic_sources.update({
    "China": "National Bureau of Statistics - Census",
    "Singapore": "SingStat 2026 - Resident population",
    "South Africa": "Statistics South Africa - Census 2022",
    "Australia": "ABS Census 2021 - Country of birth",
    "Canada": "Statistics Canada - Census 2021"
})

ethnic_data["United Kingdom"] = {
    2001: {
        "White British": 87.5,
        "Other White": 3.8,
        "Remaining groups": 8.7
    },
    2011: {
        "White British": 80.5,
        "Other White": 5.5,
        "Remaining groups": 14.0
    },
    2021: {
        "White British": 74.4,
        "Other White": 7.3,
        "Remaining groups": 18.3
    }
}

ethnic_sources["United Kingdom"] = (
    "ONS Census 2001, 2011 and 2021. "
    "England and Wales only."
)