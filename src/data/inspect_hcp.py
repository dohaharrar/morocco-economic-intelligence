
import json
from pathlib import Path
from openpyxl import load_workbook


# 1. Define project paths
project_root = Path(__file__).resolve().parents[2]

input_data = project_root / "data" / "raw" / "hcp" / "annuaire_2025"

output_data = project_root / "data" / "processed" / "hcp" / "inventory.json"


# 2. Function to inspect one Excel workbook
def inspect_workbook(file_path):

    workbook = load_workbook(
        filename=file_path,
        read_only=True,
        data_only=True
    )

    sheet_info = []

    # Iterate through every worksheet
    for worksheet in workbook.worksheets:

        preview = []

        max_preview_row = min(5, worksheet.max_row or 1)
        max_preview_column = min(8, worksheet.max_column or 1)

        # Read the first rows of the current worksheet
        for row in worksheet.iter_rows(
            min_row=1,
            max_row=max_preview_row,
            max_col=max_preview_column,
            values_only=True
        ):
            preview.append(list(row))

        # Save information about the current worksheet
        sheet_info.append({
            "sheet_name": worksheet.title,
            "rows": worksheet.max_row,
            "columns": worksheet.max_column,
            "preview": preview
        })

    workbook.close()

    return {
        "file_name": file_path.name,
        "sheets_info": sheet_info
    }


# 3. Main function: inspect all Excel files
def main():

    if not input_data.is_dir():
        raise FileNotFoundError(
            f"Input directory not found: {input_data}"
        )

    excel_files = sorted(input_data.glob("*.xlsx"))

    print("Number of files:", len(excel_files))

    if not excel_files:
        raise FileNotFoundError("No Excel files found.")

    inventory = []

    for file_path in excel_files:

        print("Inspecting:", file_path.name)

        file_info = inspect_workbook(file_path)

        inventory.append(file_info)

    # Create the output directory if it does not exist
    output_data.parent.mkdir(parents=True, exist_ok=True)

    # Save the inventory as a JSON file
    with output_data.open("w", encoding="utf-8") as json_file:

        json.dump(
            {
                "source": "HCP Annuaire Statistique 2025",
                "number_of_files": len(inventory),
                "files": inventory
            },
            json_file,
            ensure_ascii=False,
            indent=2,
            default=str
        )

    print("Inventory saved to:", output_data)


# 4. Execute main when this file is run directly
if __name__ == "__main__":
    main()


