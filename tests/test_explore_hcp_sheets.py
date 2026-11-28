
import pytest

import src.data.explore_hcp_sheets as explorer

from src.data.explore_hcp_sheets import has_non_empty_preview

@pytest.mark.parametrize(
    ("preview", "expected"),
    [
        ([[None, None], [None, None]], False),
        ([["Year", 2020], [None, 2021]], True),
        ([[0, None], [None, None]], True),
    ],
)
def test_has_non_empty_preview(preview, expected):

    sheet = {"preview": preview}

    assert has_non_empty_preview(sheet) is expected

def test_load_inventory_success(tmp_path, monkeypatch):

    expected = {
        "number_of_files": 1,
        "files": []
    }

    inventory_path = tmp_path / "inventory.json"

    inventory_path.write_text(
        '{"number_of_files": 1, "files": []}',
        encoding="utf-8"
    )

    monkeypatch.setattr(
        explorer,
        "INVENTORY_PATH",
        inventory_path
    )

    result = explorer.load_inventory()

    assert result == expected

def test_load_inventory_file_not_found(tmp_path, monkeypatch):

    inventory_path = tmp_path / "missing_inventory.json"

    monkeypatch.setattr(
        explorer,
        "INVENTORY_PATH",
        inventory_path
    )

    with pytest.raises(FileNotFoundError, match="Inventory file not found"):
        explorer.load_inventory()
