

from pathlib import Path
import pandas as pd


# Imports and configuration

project_root = Path(__file__).resolve().parents[2]
file_path = project_root / "data" / "raw" / "hcp" / "annuaire_2025" / "18. Commerce extérieur_AS 2025.xlsx"
sheet_name = "2"
year_columns = ["2024", "2023", "2022", "2021", "2020"]
chronological_years = ["2020", "2021", "2022", "2023", "2024"]

indicator_patterns = {
    "exports": "Exportations FAB",
    "imports": "Importations CAF",
    "trade_balance": "Déficit commercial",
    "coverage_rate": "Taux de couverture"
}


# Data extraction

df = pd.read_excel(file_path, sheet_name=sheet_name, header=None, nrows=30)
df.columns = ["indicator", "2024", "2023", "2022", "2021", "2020", "indicator_ar"]

print("\nDATA EXTRACTION")
print("Dataset shape:", df.shape)
print(df.head())


# Data selection

df["indicator"] = df["indicator"].astype("string").str.strip()

selection_mask = df["indicator"].str.contains("Exportations FAB|Importations CAF|Déficit commercial|Taux de couverture", case=False, regex=True, na=False)
analysis_df = df.loc[selection_mask, ["indicator"] + year_columns].copy()

print("\nSELECTED ECONOMIC INDICATORS")
print(analysis_df.to_string(index=False))


# Data preparation

for year in year_columns:
    analysis_df[year] = pd.to_numeric(analysis_df[year], errors="coerce")

for indicator_name, pattern in indicator_patterns.items():
    indicator_mask = analysis_df["indicator"].str.contains(pattern, case=False, regex=True, na=False)
    analysis_df.loc[indicator_mask, "indicator"] = indicator_name

analysis_df = analysis_df.set_index("indicator")
values_df = analysis_df.copy()

print("\nPREPARED DATA")
print(values_df)
print("\nDATA TYPES")
print(values_df.dtypes)


# Data quality checks

print("\nMISSING VALUES")
print(values_df.isna().sum())

print("\nDUPLICATED INDICATORS")
print("Number of duplicated indicators:", values_df.index.duplicated().sum())

if values_df.isna().any().any():
    raise ValueError("Missing or non-numeric values were detected.")

if values_df.index.duplicated().any():
    raise ValueError("Duplicate indicators were detected.")

expected_indicators = list(indicator_patterns.keys())
missing_indicators = [indicator for indicator in expected_indicators if indicator not in values_df.index]

if missing_indicators:
    raise ValueError(f"Expected indicators not found: {missing_indicators}")


# Outlier detection using the IQR method

print("\nOUTLIER DETECTION")

for indicator in values_df.index:
    indicator_values = values_df.loc[indicator, year_columns]
    q1 = indicator_values.quantile(0.25)
    q3 = indicator_values.quantile(0.75)
    iqr = q3 - q1
    lower_bound = q1 - 1.5 * iqr
    upper_bound = q3 + 1.5 * iqr
    outliers = indicator_values[(indicator_values < lower_bound) | (indicator_values > upper_bound)]
    print(f"\nIndicator: {indicator}")
    print(f"Q1: {q1:.2f}")
    print(f"Q3: {q3:.2f}")
    print(f"IQR: {iqr:.2f}")
    print(f"Lower bound: {lower_bound:.2f}")
    print(f"Upper bound: {upper_bound:.2f}")
    print("Outliers:", outliers.to_dict())


# Economic consistency checks

exports = values_df.loc["exports", year_columns]
imports = values_df.loc["imports", year_columns]
reported_trade_balance = values_df.loc["trade_balance", year_columns]
reported_coverage_rate = values_df.loc["coverage_rate", year_columns]

calculated_trade_balance = exports - imports
calculated_coverage_rate = exports / imports * 100

consistency_check = pd.DataFrame({
    "reported_trade_balance": reported_trade_balance,
    "calculated_trade_balance": calculated_trade_balance,
    "trade_balance_difference": reported_trade_balance - calculated_trade_balance,
    "reported_coverage_rate": reported_coverage_rate,
    "calculated_coverage_rate": calculated_coverage_rate,
    "coverage_difference": reported_coverage_rate - calculated_coverage_rate
})

consistency_check["trade_balance_consistent"] = consistency_check["trade_balance_difference"].abs() < 0.01
consistency_check["coverage_consistent"] = consistency_check["coverage_difference"].abs() < 0.01

print("\nECONOMIC CONSISTENCY CHECK")
print(consistency_check.round(2).to_string())


# Annual economic analysis

annual_evolution = pd.DataFrame(index=chronological_years)
annual_evolution.index.name = "year"

annual_evolution["exports"] = values_df.loc["exports", chronological_years].values
annual_evolution["imports"] = values_df.loc["imports", chronological_years].values
annual_evolution["trade_balance"] = values_df.loc["trade_balance", chronological_years].values
annual_evolution["coverage_rate"] = values_df.loc["coverage_rate", chronological_years].values

annual_evolution["exports_growth_pct"] = annual_evolution["exports"].pct_change() * 100
annual_evolution["imports_growth_pct"] = annual_evolution["imports"].pct_change() * 100
annual_evolution["coverage_change_pp"] = annual_evolution["coverage_rate"].diff()
annual_evolution["trade_balance_change"] = annual_evolution["trade_balance"].diff()

print("\nANNUAL ECONOMIC EVOLUTION")
print(annual_evolution.round(2).to_string())


# Final summary

exports_change = (annual_evolution.loc["2024", "exports"] / annual_evolution.loc["2020", "exports"] - 1) * 100
imports_change = (annual_evolution.loc["2024", "imports"] / annual_evolution.loc["2020", "imports"] - 1) * 100
coverage_change = annual_evolution.loc["2024", "coverage_rate"] - annual_evolution.loc["2020", "coverage_rate"]

print("\nANALYSIS SUMMARY")
print("Exports cumulative change (2020-2024):", round(exports_change, 2), "%")
print("Imports cumulative change (2020-2024):", round(imports_change, 2), "%")
print("Coverage rate change (2020-2024):", round(coverage_change, 2), "percentage points")
