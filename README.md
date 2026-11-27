# Morocco Economic Intelligence

**An open-source project dedicated to exploring, structuring, and analyzing Moroccan economic data.**

## Overview

Morocco Economic Intelligence is a data-driven project focused on understanding the Moroccan economy through statistical data analysis, applied economics, and machine learning.

The project aims to build a structured and reproducible environment for collecting, processing, analyzing, and eventually modeling economic indicators related to Morocco.

It combines economic reasoning with practical data science and software engineering.

## Objectives

The main objectives are to:

- Collect and organize reliable Moroccan economic data.
- Build reproducible data-processing pipelines.
- Explore economic indicators and identify meaningful patterns.
- Apply statistical analysis and econometric methods to economic questions.
- Develop machine learning models for economic analysis and forecasting.
- Produce clear, interpretable, and data-driven insights into the Moroccan economy.

## Data Sources

The initial phase focuses on the **2025 Statistical Yearbook (Annuaire Statistique 2025)** published by Morocco's High Commission for Planning (*Haut-Commissariat au Plan — HCP*).

The dataset contains 23 Excel workbooks covering different areas of the Moroccan economy and society.

Six priority areas have initially been selected:

| Economic area | HCP workbook |
|---|---|
| Employment and wages | Emploi et salaire |
| Price indices | Indice des prix |
| Foreign trade | Commerce extérieur |
| Money and credit | Monnaie et crédits |
| Public finance | Finances publiques |
| National accounts | Comptes nationaux |

These six workbooks contain a total of 115 worksheets.

**Data handling:** Original Excel files are stored locally and excluded from version control. The repository focuses on code, documentation, and reproducible processing workflows.

## Current Progress

The initial data-exploration phase includes:

- Setting up a Python project structure and virtual environment.
- Collecting and extracting the HCP Statistical Yearbook 2025.
- Inspecting 23 Excel workbooks and their worksheets.
- Generating a JSON inventory containing workbook metadata and sample previews.
- Identifying six priority economic workbooks.
- Building scripts to summarize and inspect the available data.

This is an ongoing project. Data cleaning, statistical analysis, econometric modeling, and machine learning are planned future stages.

## Repository Structure

```text
morocco-economic-intelligence/
│
├── data/
│   ├── raw/                 # Original datasets (not tracked by Git)
│   └── processed/           # Processed data and generated inventories
│
├── docs/                    # Project and data documentation
├── notebooks/               # Exploratory analysis and experiments
│
├── src/
│   └── data/
│       ├── __init__.py
│       ├── inspect_hcp.py
│       └── explore_hcp_sheets.py
│
├── tests/                   # Automated tests
│
├── .gitignore
├── requirements.txt
└── README.md
```
## Technologies

### Currently used

- **Python** — Main programming language.
- **OpenPyXL** — Reading and inspecting Excel workbooks.
- **JSON** — Storing structured metadata generated during data inspection.
- **Pathlib** — Managing project paths and file operations.
- **Git** — Version control.

### Planned for upcoming stages

- **Pandas and NumPy** — Data manipulation and numerical analysis.
- **Matplotlib and Seaborn** — Statistical data visualization.
- **Scikit-learn** — Machine learning.
- **Jupyter** — Interactive data exploration.
- **Pytest** — Automated testing.
- **GitHub** — Project hosting and collaboration.

## Getting Started

### 1. Clone the repository

```bash
git clone <REPOSITORY_URL>
cd morocco-economic-intelligence
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

On Linux and macOS:

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Prepare the HCP dataset

Download the HCP Statistical Yearbook 2025 and extract its Excel workbooks into:

```text
data/raw/hcp/annuaire_2025/
```

The original data files are not included in this repository.

### 6. Generate the workbook inventory

```bash
python src/data/inspect_hcp.py
```

This script inspects the Excel workbooks and generates:

```text
data/processed/hcp/inventory.json
```

### 7. Explore the inventory

```bash
python src/data/explore_hcp_sheets.py
```

This script provides a general overview of the available workbooks and a more detailed inspection of the six priority economic areas.

