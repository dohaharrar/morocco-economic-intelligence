# Morocco's Foreign Trade Analysis (2020–2024)

## 1. Purpose of the Analysis

This study examines the evolution of Morocco's foreign trade between 2020 and 2024, using data published by the High Commission for Planning (HCP) in the 2025 Statistical Yearbook of Morocco.

The main objectives are to:

- Examine the dynamics of merchandise exports and imports.
- Assess the evolution of the trade balance.
- Analyze the extent to which exports cover imports.
- Identify the main trends observed over the study period.

The analysis focuses on four economic indicators:

- Merchandise exports (FOB).
- Merchandise imports (CIF).
- Trade balance.
- Export coverage ratio.

## 2. Data Source and Scope

**Source:** High Commission for Planning (HCP), 2025 Statistical Yearbook of Morocco.

**Dataset:** Evolution of merchandise trade transactions.

**Study period:** 2020–2024.

**Frequency:** Annual.

**Number of observations:** Five annual observations for each of the four indicators.

The original table's unit of measurement must be confirmed from the HCP source before assigning a monetary unit to the results.

### Indicator Definitions

- **FOB (Free On Board):** The value of exported goods measured according to the Free On Board valuation convention.
- **CIF (Cost, Insurance and Freight):** The value of imported goods including the cost of the goods, insurance and freight to the agreed destination.
- **Trade balance:** The difference between exports and imports.
- **Export coverage ratio:** The ratio of exports to imports, expressed as a percentage.

## 3. Methodological Approach

The analysis follows a structured data processing and validation workflow.

### 3.1. Data Extraction and Selection

Data are extracted from the HCP Excel workbook. The four indicators relevant to the study are selected to create a dedicated dataset for foreign trade analysis.

### 3.2. Data Preparation

Annual values are converted into numeric format to enable statistical and economic calculations.

Indicator labels are also standardized to facilitate data manipulation in Python.

### 3.3. Data Quality Assessment

Several checks are performed:

- Detection of missing values.
- Identification of duplicated indicators.
- Verification of data types.
- Exploratory detection of potential outliers using the Interquartile Range (IQR) method.

The checks reveal no missing values, no duplicated indicators and no outliers according to the calculated IQR bounds.

However, the absence of detected outliers does not constitute definitive proof that the dataset is free from anomalies.

### 3.4. Economic Consistency Checks

Two indicators are independently recalculated using exports and imports.

**Trade balance:**

Trade Balance = Exports − Imports

**Export coverage ratio:**

Export Coverage Ratio = (Exports / Imports) × 100

The recalculated values are compared with the figures published by the HCP.

The results are consistent across all five years, with zero differences at the precision of the available data.

### 3.5. Dynamic Analysis

Annual changes in exports and imports are examined using growth rates:

Growth Rate (%) = [(Value in year t / Value in year t−1) − 1] × 100

Changes in the export coverage ratio are calculated in percentage points rather than growth rates.

This distinction makes it possible to differentiate changes in trade flows from changes in the ratio between exports and imports.

## 4. Main Results

### 4.1. Evolution of Exports and Imports

| Year | Exports | Imports |
|---|---:|---:|
| 2020 | 263,088.55 | 422,860.74 |
| 2021 | 329,404.87 | 528,571.08 |
| 2022 | 428,611.93 | 737,440.74 |
| 2023 | 430,208.82 | 715,752.15 |
| 2024 | 456,341.80 | 761,272.13 |

*The measurement unit follows the original HCP table and must be confirmed before the results are assigned a monetary unit.*

Between 2020 and 2024, exports increased by a cumulative 73.46%, while imports rose by 80.03%.

Both trade flows therefore expanded over the period, but imports experienced stronger cumulative growth than exports.

### 4.2. Annual Trade Dynamics

| Year | Export Growth | Import Growth |
|---|---:|---:|
| 2021 | 25.21% | 25.00% |
| 2022 | 30.12% | 39.52% |
| 2023 | 0.37% | -2.94% |
| 2024 | 6.07% | 6.36% |

**2021: Parallel growth in trade flows**

Exports and imports increased at very similar rates. Export growth was slightly higher than import growth.

**2022: Stronger acceleration in imports**

Imports increased by 39.52%, compared with 30.12% for exports.

This difference in growth rates coincided with a deterioration in the trade balance and a decline in the export coverage ratio.

**2023: Relative improvement in the trade balance**

Exports increased only marginally, while imports declined by 2.94%.

The decline in imports contributed to an improvement in the trade balance and a recovery in the export coverage ratio.

**2024: Renewed growth in both trade flows**

Both exports and imports increased again. However, imports grew slightly faster, resulting in a small decline in the export coverage ratio.

## 5. Analysis of the Export Coverage Ratio

The export coverage ratio measures the proportion of imports covered by merchandise exports.

| Year | Export Coverage Ratio |
|---|---:|
| 2020 | 62.22% |
| 2021 | 62.32% |
| 2022 | 58.12% |
| 2023 | 60.11% |
| 2024 | 59.94% |

Between 2020 and 2024, the export coverage ratio declined by 2.27 percentage points.

In 2024, exports represented approximately 59.94% of the value of imports.

This development reflects the stronger cumulative growth of imports compared with exports over the study period.

However, the merchandise export coverage ratio alone does not measure the country's overall external balance. It does not account for trade in services, income flows or current transfers.

## 6. Main Economic Findings

1. Morocco's merchandise trade expanded between 2020 and 2024, with increases in both exports and imports.
2. Imports grew faster cumulatively than exports, coinciding with a deterioration in the export coverage ratio over the period.
3. 2022 stands out as a year of particularly marked deterioration, while 2023 shows a relative improvement in the trade balance.

These findings describe observed trends but do not, by themselves, establish their underlying economic causes.

A more explanatory analysis would require additional data on international prices, domestic demand, the sectoral composition of exports and imports, and Morocco's main trading partners.


**Project:** Morocco Economic Intelligence  
**Statistical source:** HCP – 2025 Statistical Yearbook of Morocco  
**Scope:** Foreign Trade, 2020–2024  
**Analysis tools:** Python, pandas
