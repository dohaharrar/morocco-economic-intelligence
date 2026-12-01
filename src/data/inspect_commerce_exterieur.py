
from pathlib import Path
import pandas as pd 
PROJECT_ROOT=Path(__file__).resolve().parents[2] # Dossier principal de tout le projet 
FILE_PATH=(PROJECT_ROOT/"data"/"raw"/"hcp"/"annuaire_2025"/"18. Commerce extérieur_AS 2025.xlsx")
SHEET_NAME = "2"
df=pd.read_excel(FILE_PATH,sheet_name=SHEET_NAME,header=None ,nrows=30)
df.columns=["indicateur", "2024","2023","2022","2021","2020","indicateur_ar"]
print("Les colonnes sont : " , df.columns)
print("La ligne des années :" )
print(df.iloc[5])
print("Dimension :",df.shape)
mask = (
    df.iloc[:, 0].str.contains("Exportations", na=False)
    |
    df.iloc[:, 0].str.contains("Importations", na=False)
    |
    df.iloc[:, 0].str.contains("Déficit commercial", na=False)
    |
    df.iloc[:, 0].str.contains("Taux de couverture", na=False)
)
df_clean = df.loc[mask].copy()
print("\nLes indicateurs sélectionnés :")
print(df_clean)

print("\nTypes des colonnes :")
print(df_clean.dtypes)

print("\nValeurs de la colonne 2024 :", df_clean["2024"].tolist())
print("\nValeurs de la colonne 2023 :", df_clean["2023"].tolist())

df_clean["2024"] = pd.to_numeric(df_clean["2024"])
df_clean["2023"] = pd.to_numeric(df_clean["2023"])

print("\nAprès la conversion :")
print(df_clean.dtypes)

print("\nDonnées finales :")
print(df_clean)
