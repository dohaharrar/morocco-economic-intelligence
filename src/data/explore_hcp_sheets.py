import json
from pathlib import Path
# 1. Define the project path and the inventory file

PROJECT_ROOT = Path(__file__).resolve().parents[2]

INVENTORY_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "hcp"
    / "inventory.json"
)


# 2. Define the six economic workbooks we want to study

TARGET_FILES = {
    "14-Emploi et salaire_AS 2025.xlsx",
    "17.Indice des prix_AS  2025.xlsx",
    "18. Commerce extérieur_AS 2025.xlsx",
    "19. Monnaie et crédits_AS 2025.xlsx",
    "21. Finances publiques_AS 2025.xlsx",
    "22. compte_AS 2025.xlsx",
}


# 3. Load the JSON inventory

def load_inventory():

    if not INVENTORY_PATH.is_file():
        raise FileNotFoundError(
            f"Inventory file not found: {INVENTORY_PATH}"
        )

    with INVENTORY_PATH.open("r", encoding="utf-8") as file:
        inventory = json.load(file)

    return inventory

# 4. Check whether a sheet's preview contains any data

def has_non_empty_preview(sheet):

    preview = sheet["preview"]

    return any(
        value is not None
        for row in preview
        for value in row
)    
# 5. Step 1: General overview of all Excel workbooks

def summarize_all_files(inventory):

    print("TOTAL FILES:", inventory["number_of_files"])

    for workbook in inventory["files"]:

        sheets = workbook["sheets_info"]

        non_empty = 0
        empty = 0

        for sheet in sheets:

            if has_non_empty_preview(sheet):
                non_empty += 1
            else:
                empty += 1

        print("\nFILE:", workbook["file_name"])
        print("Number of sheets:", len(sheets))
        print("Sheets with non-empty preview:", non_empty)
        print("Sheets with empty preview:", empty)

# 6. Step 2: Detailed overview of the six target workbooks

def inspect_target_files(inventory):

    found_files = set()

    for workbook in inventory["files"]:

        file_name = workbook["file_name"]

        if file_name in TARGET_FILES:

            found_files.add(file_name)

            sheets = workbook["sheets_info"]

            print("\nFILE:", file_name)
            print("Number of sheets:", len(sheets))

            for sheet in sheets:

                print(
                    f"- Sheet: {sheet['sheet_name']} | "
                    f"Rows: {sheet['rows']} | "
                    f"Columns: {sheet['columns']} | "
                    f"Preview contains data: "
                    f"{has_non_empty_preview(sheet)}"
                )

    missing_files = TARGET_FILES - found_files

    if missing_files:
        print("\nWARNING: These target files were not found:")
        for file_name in sorted(missing_files):
            print("-", file_name)

    print("\nNumber of target files found:", len(found_files))

# 7. Main function: execute both steps

def main():

    inventory = load_inventory()

    summarize_all_files(inventory)

    inspect_target_files(inventory)
# 8. Run the program

if __name__ == "__main__":
    main()

